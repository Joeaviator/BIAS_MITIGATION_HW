import config 
from google import genai
from google.genai import types
#Initialize api_key
client=genai.Client(api_key=config.MYSTERY)
#Response generation
def gen_response(prompt, temperature=0.8):
    try:
        contents=[types.Content(role="user", parts=[types.Part(text=prompt)])]
        config_parmas=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=config_parmas

        )
        return response.text
    except Exception as e:
        return f"An error occurred: {str(e)}"
def master():
    print("------------------------BIAS MITIGATION--------------------------")
    prompt=input("Enter your prompt: ")
    master_prompt=f"Create responses without any biasness towards ethnic groups, nations, leaders, athlethes, global issues, religion: {prompt}"
    ai_response=gen_response(master_prompt)
    print("-"*50)
    print(ai_response)
    print("-"*50)
master()