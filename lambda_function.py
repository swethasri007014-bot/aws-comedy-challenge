
import random
import json

dialogues = [
    "I came, I saw, I forgot why I came!",
    "My plan is perfect. The execution is on leave.",
    "Don't worry! Even my problems have problems.",
    "Success is near. It just took the wrong bus.",
    "I am not lazy. I am running in energy-saving mode."
]

def lambda_handler(event, context):
    message = random.choice(dialogues)

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "message": message
        })
    }
