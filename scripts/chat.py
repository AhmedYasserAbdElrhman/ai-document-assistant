from groq_client import send_messages

history_char_limit = 4000
def check_history_limit(messages, history_char_limit):
    history_char_count = sum(len(message["content"]) for message in messages)
    if history_char_count > history_char_limit:
        raise SystemExit(f"Conversation history is too long.\nCount {history_char_count}")



first_question = {
        "role": "user",
        "content": "What do you know about AI Agents ?"
    }
messages = [
    {
        "role": "system",
        "content": "You are an assistant. Keep your answers in 100 words."
    },
    first_question
    
]
check_history_limit(messages, history_char_limit)
first_response = send_messages(messages, 512, temperature=0.8)
print("First response:", first_response.choices[0].message.content)
print("Usage:", first_response.usage)
first_message = first_response.choices[0].message
messages.append({"role": first_message.role, "content": first_message.content})
second_question = {
    "role": "user",
    "content": "Pick one capability you just mentioned and give me a short example."
}
messages.append(second_question)
check_history_limit(messages, history_char_limit)
second_response = send_messages(messages, 512, temperature=0.2)
print("Second response:", second_response.choices[0].message.content)
print("Usage:", second_response.usage)
second_message = second_response.choices[0].message
messages.append({"role": second_message.role, "content": second_message.content})
third_question = {
    "role": "user",
    "content": "What kind of agent did you describe in your previous example? Answer in a few words.."
}
messages.append(third_question)
check_history_limit(messages, history_char_limit)
third_response = send_messages(messages, 512, temperature=0.2)
print("Third response:", third_response.choices[0].message.content)
print("Usage:", third_response.usage)