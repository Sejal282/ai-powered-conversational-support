from app.services.intent_service import detect_intents
from app.services.router_service import route_intents

from app.services.delivery_resolution_service import (
    resolve_delivery_investigation
)

from app.services.delivery_verification_service import (
    start_delivery_verification,
    interpret_verification_response
)

from app.services.order_service import (
    extract_order_id,
    lookup_order
)

from app.services.delivery_service import investigate_delivery

from app.services.cancellation_service import (
    check_cancellation_eligibility,
    cancel_order
)

from app.services.refund_service import (
    check_refund_eligibility,
    process_refund
)

from app.services.payment_service import (
    detect_payment_issue_type,
    investigate_payment
)

from app.services.ticket_service import create_support_ticket

from app.services.conversation_store import (
    add_customer_message,
    add_assistant_message,
    get_conversation_history,
    save_conversation_context,
    get_conversation_context
)

from app.services.response_service import generate_response
from app.services.policy_retrieval_service import retrieve_relevant_policies
from app.services.gemini_service import generate_policy_response




def process_customer_message(
    message: str,
    conversation_id: str = None
):
    extracted_order_id = extract_order_id(message)

    if conversation_id is not None:
        add_customer_message(conversation_id, message)

    if extracted_order_id is not None:
        save_conversation_context(
            conversation_id,
            "order_id",
            extracted_order_id
        )

    context = {}

    if conversation_id is not None:
        context = get_conversation_context(conversation_id)

    intents = detect_intents(message, context)
    routes = route_intents(intents)

    order_details = None
    delivery_investigation = None
    delivery_resolution = None
    delivery_verification = None
    verification_result = None
    support_ticket = None

    cancellation_check = None
    cancellation_result = None

    refund_check = None
    refund_result = None

    payment_issue_type = None
    payment_investigation = None

    # Handle delivery verification replies
    if (
        conversation_id is not None
        and context.get("verification_step") == "CHECK_NEARBY_LOCATIONS"
    ):
        verification_result = interpret_verification_response(message)
        routes = ["DELIVERY_VERIFICATION_RESPONSE"]

        order_details = lookup_order(context.get("order_id"))

        verification_status = verification_result["verification_status"]
        next_step = verification_result["next_step"]

        save_conversation_context(
            conversation_id,
            "verification_status",
            verification_status
        )

        save_conversation_context(
            conversation_id,
            "verification_next_step",
            next_step
        )

        if next_step == "CONFIRM_PACKAGE_RECEIPT":
            save_conversation_context(
                conversation_id,
                "verification_step",
                "COMPLETED"
            )

            assistant_response = (
                "I'm glad the package was found nearby! "
                "Please confirm once you have received it."
            )

        elif next_step == "ESCALATE_DELIVERY_ISSUE":
            save_conversation_context(
                conversation_id,
                "verification_step",
                "ESCALATION_REQUIRED"
            )

            assistant_response = (
                "Thank you for checking. Since the package "
                "could not be found nearby, this delivery issue "
                "needs further investigation and human support."
            )

            if order_details:
                support_ticket = create_support_ticket(
                    conversation_id=conversation_id,
                    order_id=order_details["order_id"],
                    issue_category="DELIVERY_ISSUE",
                    investigation_details={
                        "investigation_status": (
                            "MARKED_DELIVERED_NOT_RECEIVED"
                        ),
                        "verification_status": verification_status,
                        "next_step": next_step,
                        "customer_response": message,
                        "verification_message": (
                            verification_result["message"]
                        )
                    }
                )

                save_conversation_context(
                    conversation_id,
                    "support_ticket_id",
                    support_ticket["ticket_id"]
                )

        elif next_step == "WAIT_FOR_NEARBY_CHECK":
            assistant_response = (
                "No problem. Please check with your family members, "
                "neighbours, or building security and let me know "
                "whether they have your package."
            )

        elif next_step == "ASK_VERIFICATION_RESULT":
            assistant_response = (
                "Thanks for checking. Could you please tell me "
                "whether anyone has your package?"
            )

        else:
            assistant_response = (
                "I'm not sure I understood. Have you found your "
                "package with a family member, neighbour, or "
                "building security?"
            )

        delivery_verification = verification_result

    # Handle cancellation confirmation
    elif (
        conversation_id is not None
        and context.get("pending_action") == "CANCEL_CONFIRMATION"
    ):
        routes = ["CANCELLATION_CONFIRMATION"]

        normalized_message = message.lower().strip().strip(" .!?")

        yes_responses = [
            "yes",
            "yes please",
            "yes proceed",
            "please proceed",
            "proceed",
            "confirm",
            "confirmed",
            "go ahead",
            "do it",
            "cancel it",
            "please cancel it"
        ]

        no_responses = [
            "no",
            "no thanks",
            "no thank you",
            "don't cancel",
            "do not cancel",
            "keep my order",
            "keep it",
            "stop"
        ]

        order_id = context.get("order_id")
        order_details = lookup_order(order_id)

        is_yes = (
            normalized_message in yes_responses
            or normalized_message.startswith("yes ")
            or normalized_message.startswith("yes,")
            or normalized_message.startswith("please proceed")
            or normalized_message.startswith("go ahead")
            or normalized_message.startswith("proceed with")
            or normalized_message.startswith("confirm ")
            or normalized_message.startswith("please cancel")
        )

        is_no = (
            normalized_message in no_responses
            or normalized_message.startswith("no ")
            or normalized_message.startswith("no,")
            or normalized_message.startswith("don't cancel")
            or normalized_message.startswith("do not cancel")
            or normalized_message.startswith("keep my order")
            or normalized_message.startswith("keep it")
        )

        if is_yes:
            cancellation_result = cancel_order(order_details)

            save_conversation_context(
                conversation_id,
                "pending_action",
                ""
            )

            save_conversation_context(
                conversation_id,
                "cancellation_status",
                cancellation_result["cancellation_status"]
            )

            assistant_response = cancellation_result["message"]

        elif is_no:
            save_conversation_context(
                conversation_id,
                "pending_action",
                ""
            )

            save_conversation_context(
                conversation_id,
                "cancellation_status",
                "DECLINED_BY_CUSTOMER"
            )

            assistant_response = (
                "No problem. Your cancellation request has been stopped. "
                "Your order has not been cancelled."
            )

        else:
            assistant_response = (
                "Please confirm your cancellation request by replying "
                "'Yes' to cancel your order or 'No' to keep it."
            )


    else:
        # Handle delivery investigation
        if "DELIVERY_INVESTIGATION" in routes:
            if context.get("order_id"):
                order_details = lookup_order(
                    context.get("order_id")
                )

            elif conversation_id is not None:
                save_conversation_context(
                    conversation_id,
                    "pending_action",
                    "DELIVERY_INVESTIGATION"
                )

        # Handle order lookup
        elif "ORDER_LOOKUP" in routes:
            order_id = extracted_order_id or context.get("order_id")

            if order_id:
                order_details = lookup_order(order_id)

            elif conversation_id is not None:
                save_conversation_context(
            conversation_id,
            "pending_action",
            "ORDER_LOOKUP"
        )

        # Continue a pending request when the customer provides an order ID
        elif (
            conversation_id is not None
            and context.get("pending_action") in [
                "ORDER_LOOKUP",
                "DELIVERY_INVESTIGATION",
                "CANCELLATION_CHECK",
                "REFUND_PROCESSING",
                "PAYMENT_INVESTIGATION"
            ]
            and extracted_order_id is not None
        ):
            pending_action = context.get("pending_action")

            routes = [pending_action]

            order_details = lookup_order(
                context.get("order_id")
            )

            if order_details:
                save_conversation_context(
                    conversation_id,
                    "pending_action",
                    ""
                )

        # Handle cancellation eligibility
        if "CANCELLATION_CHECK" in routes:
            order_id = extracted_order_id or context.get("order_id")

            if order_id:
                order_details = lookup_order(order_id)

            if not order_id:
                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "pending_action",
                        "CANCELLATION_CHECK"
                    )

                assistant_response = (
                    "Sure, I can check whether your order "
                    "is eligible for cancellation. "
                    "Please share your order ID."
                )

            else:
                cancellation_check = check_cancellation_eligibility(
                    order_details
                )

                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "cancellation_status",
                        cancellation_check["cancellation_status"]
                    )

                if cancellation_check["eligible"]:
                    assistant_response = (
                        f"Your order ({order_id}) is eligible "
                        "for cancellation. Would you like me "
                        "to proceed with the cancellation?"
                    )

                    if conversation_id is not None:
                        save_conversation_context(
                            conversation_id,
                            "pending_action",
                            "CANCEL_CONFIRMATION"
                        )

                else:
                    assistant_response = cancellation_check["message"]

        # Handle refund processing
        if "REFUND_PROCESSING" in routes:
            order_id = context.get("order_id")

            if not order_id:
                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "pending_action",
                        "REFUND_PROCESSING"
                    )

                assistant_response = (
                    "Sure, I can check your refund eligibility. "
                    "Please share your order ID."
                )

            else:
                order_details = lookup_order(order_id)

                refund_check = check_refund_eligibility(
                    order_details
                )

                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "refund_status",
                        refund_check["refund_status"]
                    )

                    save_conversation_context(
                        conversation_id,
                        "pending_action",
                        ""
                    )

                if refund_check["eligible"]:
                    refund_result = process_refund(order_details)

                    if conversation_id is not None:
                        save_conversation_context(
                            conversation_id,
                            "refund_status",
                            refund_result["refund_status"]
                        )

                    assistant_response = refund_result["message"]

                else:
                    assistant_response = refund_check["message"]

        # Handle payment investigation

        # Handle payment investigation
        if "PAYMENT_INVESTIGATION" in routes:
            payment_issue_type = (
                context.get("payment_issue_type")
                or detect_payment_issue_type(message)
            )

            if payment_issue_type == "UNKNOWN_PAYMENT_ISSUE":
                assistant_response = (
                    "I can help investigate your payment issue. "
                    "Were you charged twice, or did your payment "
                    "fail even though money was deducted?"
                )

            else:
                original_payment_message = context.get(
                    "payment_customer_message"
                )

                if not original_payment_message:
                    original_payment_message = message

                    if conversation_id is not None:
                        save_conversation_context(
                            conversation_id,
                            "payment_customer_message",
                            message
                        )

                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "payment_issue_type",
                        payment_issue_type
                    )

                order_id = context.get("order_id")

                if not order_id:
                    if conversation_id is not None:
                        save_conversation_context(
                            conversation_id,
                            "pending_action",
                            "PAYMENT_INVESTIGATION"
                        )

                    assistant_response = (
                        "I can investigate this payment issue. "
                        "Please share your order ID."
                    )

                else:
                    order_details = lookup_order(order_id)

                    payment_investigation = investigate_payment(
                        order_id,
                        payment_issue_type
                    )

                    if conversation_id is not None:
                        save_conversation_context(
                            conversation_id,
                            "payment_investigation_status",
                            payment_investigation[
                                "investigation_status"
                            ]
                        )

                        save_conversation_context(
                            conversation_id,
                            "pending_action",
                            ""
                        )

                    if (
                        payment_investigation.get("next_step")
                        == "CREATE_PAYMENT_TICKET"
                    ):
                        if conversation_id is not None:
                            support_ticket = create_support_ticket(
                                conversation_id=conversation_id,
                                order_id=order_id,
                                issue_category="PAYMENT_ISSUE",
                                investigation_details={
                                    "payment_issue_type": (
                                        payment_issue_type
                                    ),
                                    "investigation_status": (
                                        payment_investigation[
                                            "investigation_status"
                                        ]
                                    ),
                                    "payment_details": (
                                        payment_investigation.get(
                                            "payment_details"
                                        )
                                    ),
                                    "customer_message": (
                                        original_payment_message
                                    ),
                                    "investigation_message": (
                                        payment_investigation["message"]
                                    )
                                }
                            )

                            save_conversation_context(
                                conversation_id,
                                "support_ticket_id",
                                support_ticket["ticket_id"]
                            )

                            assistant_response = (
                                payment_investigation["message"]
                                + " I've created a support ticket "
                                "for further investigation."
                            )

                        else:
                            assistant_response = (
                                payment_investigation["message"]
                                + " Please contact customer support "
                                "for further investigation."
                            )

                    else:
                        assistant_response = (
                            payment_investigation["message"]
                        )

        # Handle direct human support escalation
        if "HUMAN_ESCALATION" in routes:

            order_id = (
                extracted_order_id
                or context.get("order_id")
                or "NOT_PROVIDED"
            )

            support_ticket = create_support_ticket(
                conversation_id=conversation_id,
                order_id=order_id,
                issue_category="HUMAN_SUPPORT",
                investigation_details={
                    "escalation_reason": (
                        "Customer requested human support"
                    ),
                    "customer_message": message,
                    "escalation_status": "PENDING_AGENT"
                }
            )

            if conversation_id is not None:
                save_conversation_context(
                    conversation_id,
                    "support_ticket_id",
                    support_ticket["ticket_id"]
                )

            assistant_response = (
                "I've created a support ticket "
                f"({support_ticket['ticket_id']}) for you. "
                "A human support agent can assist you "
                "with this request."
            )
        # Run delivery investigation business rules
        if "DELIVERY_INVESTIGATION" in routes and order_details:
            delivery_investigation = investigate_delivery(order_details)

            delivery_resolution = resolve_delivery_investigation(
                delivery_investigation
            )

            if (
                delivery_resolution.get("action")
                == "DELIVERY_VERIFICATION"
            ):
                delivery_verification = start_delivery_verification(
                    order_details
                )

                if conversation_id is not None:
                    save_conversation_context(
                        conversation_id,
                        "verification_step",
                        "CHECK_NEARBY_LOCATIONS"
                    )

                    save_conversation_context(
                        conversation_id,
                        "verification_status",
                        "WAITING_FOR_CUSTOMER"
                    )


        # Generate normal responses for other requests
        if (
            "CANCELLATION_CHECK" not in routes
            and "CANCELLATION_CONFIRMATION" not in routes
            and "REFUND_PROCESSING" not in routes
            and "PAYMENT_INVESTIGATION" not in routes
            and "HUMAN_ESCALATION" not in routes
        ):


            # Retrieve relevant support policies using RAG.
            if "KNOWLEDGE_RETRIEVAL" in routes:

                relevant_policies = retrieve_relevant_policies(
                    message,
                    top_k=2
                )


                if relevant_policies:
                    try:
                        # Generate an answer using Gemini
                        # and the retrieved support policies.
                        generated_answer = generate_policy_response(
                            message,
                            relevant_policies
                        )

                        # Preserve the policy title expected by the API.
                        best_policy = relevant_policies[0]

                        assistant_response = (
                            f"{best_policy['category']}\n\n"
                            f"{generated_answer}"
                        )

                    except Exception as error:
                        print(
                            "Gemini generation failed. "
                            "Using policy-based fallback:",
                            str(error)
                        )

                        best_policy = relevant_policies[0]

                        assistant_response = (
                            f"According to our {best_policy['category']}: "
                            f"{best_policy['content']}"
                        )

                else:
                    assistant_response = (
                        "I couldn't find a relevant support policy. "
                        "Please contact our support team for assistance."
                    )


            else:
                assistant_response = generate_response(
                    routes,
                    order_details,
                    context.get("order_id"),
                    delivery_investigation
                )

            if delivery_verification:
                assistant_response = delivery_verification["question"]


    # Save assistant response
    if conversation_id is not None:
        add_assistant_message(
            conversation_id,
            assistant_response
        )

        context = get_conversation_context(conversation_id)

    conversation = []

    if conversation_id is not None:
        conversation = get_conversation_history(conversation_id)

    return {
        "conversation_id": conversation_id,
        "received_message": message,
        "intents": intents,
        "routes": routes,
        "conversation_history": conversation,
        "conversation_context": context,
        "order_details": order_details,
        "delivery_investigation": delivery_investigation,
        "delivery_resolution": delivery_resolution,
        "delivery_verification": delivery_verification,
        "verification_result": verification_result,
        "cancellation_check": cancellation_check,
        "cancellation_result": cancellation_result,
        "refund_check": refund_check,
        "refund_result": refund_result,
        "payment_issue_type": payment_issue_type,
        "payment_investigation": payment_investigation,
        "support_ticket": support_ticket,
        "assistant_response": assistant_response,
        "status": "processed"
    }
