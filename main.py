from nlp_module import analyze_sentiment
from security_module import mask_sensitive_data
from ai_ops_module import predict_category_and_time
from analytics_module import log_ticket
from datetime import datetime  # [web:7]


def run():
    print("=== Intelligent IT Support Ticket System (CLI) ===")
    print("This system will analyze your issue and generate a ticket.\n")

    try:
        user_input = input("Describe your issue: ").strip()
        if not user_input:
            print("No issue description provided. Exiting.")
            return

        # Step 1: Security – mask sensitive data (e.g., emails)
        secured_text = mask_sensitive_data(user_input)

        # Step 2: NLP – analyze sentiment
        sentiment_score = analyze_sentiment(secured_text)

        # Step 3: AI Ops / SPM – predict category, priority, and effort
        category, priority, estimated_hours = predict_category_and_time(
            secured_text, sentiment_score
        )

        # Step 4: Print ticket receipt
        print("\n--- Ticket Receipt ---")
        print(f"Time: {datetime.now().isoformat()}")
        print(f"Original Description: {user_input}")
        print(f"Secured Description: {secured_text}")
        print(f"Sentiment Polarity: {sentiment_score:.3f}")
        print(f"Category: {category}")
        print(f"Priority: {priority}")
        print(f"Estimated Resolution Time: {estimated_hours} hours")
        print("----------------------\n")

        # Step 5: Log analytics
        ticket_record = {
            "Date": datetime.now().isoformat(),
            "Category": category,
            "Priority": priority,
            "Sentiment": sentiment_score,
        }
        log_ticket(ticket_record)

        print("Your ticket has been logged successfully.")
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
    except Exception as e:
        print(f"[MAIN ERROR] An unexpected error occurred: {e}")


if __name__ == "__main__":
    run()
