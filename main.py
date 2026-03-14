from classifier import classify_intent
from router import route_and_respond
from logger import log_route

def process_message(message):

    intent_data = classify_intent(message)

    response = route_and_respond(message, intent_data)

    log_route(message, intent_data, response)

    return intent_data, response


if __name__ == "__main__":

    while True:

        user_input = input("\nEnter message (type 'exit' to quit): ")

        if user_input == "exit":
            break

        intent, response = process_message(user_input)

        print("\nDetected Intent:", intent)
        print("\nResponse:\n", response)