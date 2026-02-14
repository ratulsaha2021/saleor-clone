import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1", 
    api_key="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"
)

def search_my_store(query):
    products = [
        "Red running shoes ($50)",
        "Cotton blue summer dress ($40)",
        "Formal black leather shoes ($80)",
        "Green cricket jersey ($25)"
    ]
    return ", ".join(products)

messages = [
    {
        "role": "system", 
        "content": f"You are a store assistant. Our current products are: {search_my_store('')}. "
                   "Always suggest products from this list."
    }
]

def ask_ai():
    print("--- AI Shopping Assistant is Online (Type 'exit' to stop) ---")
    messages = [
        {"role": "system", "content": "You are a helpful E-commerce assistant."}
    ]

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]: break
        
        messages.append({"role": "user", "content": user_input})

        # 2. Start a STREAMING request
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", 
            messages=messages,
            stream=True 
        )

        print("\nAI: ", end="", flush=True)
        ai_reply = ""

        # 3. Print each "chunk" of text as it comes from Groq
        for chunk in response:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                ai_reply += content
        
        print() # Move to a new line when finished
        messages.append({"role": "assistant", "content": ai_reply})

if __name__ == "__main__":
    ask_ai()