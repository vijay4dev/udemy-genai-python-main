from dotenv import load_dotenv
import google.generativeai as genai
import requests
from pydantic import BaseModel, Field
from typing import Optional
import json
import os

load_dotenv()

# Configure Gemini with your API key
genai.configure(api_key="")  # Make sure to set GOOGLE_API_KEY in your .env file

def run_command(cmd: str):
    result = os.system(cmd)
    return result

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    
    return "Something went wrong"

available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    for every tool call wait for the observe step which is the output from the called tool.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to the displayed to the user).
    - Always output valid JSON

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string" }

    Available Tools:
    - get_weather(city: str): Takes city name as an input string and returns the weather info about the city.
    - run_command(cmd: str): Takes a system linux command as string and executes the command on user's system and returns the output from that command
    
    Example 1:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN", "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS method" }
    PLAN: { "step": "PLAN", "content": "Yes, The BODMAS is correct thing to be done here" }
    PLAN: { "step": "PLAN", "content": "first we must multiply 3 * 5 which is 15" }
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 15 / 10" }
    PLAN: { "step": "PLAN", "content": "We must perform divide that is 15 / 10  = 1.5" }
    PLAN: { "step": "PLAN", "content": "Now the new equation is 2 + 1.5" }
    PLAN: { "step": "PLAN", "content": "Now finally lets perform the add 3.5" }
    PLAN: { "step": "PLAN", "content": "Great, we have solved and finally left with 3.5 as ans" }
    OUTPUT: { "step": "OUTPUT", "content": "3.5" }

    Example 2:
    START: What is the weather of Delhi?
    PLAN: { "step": "PLAN", "content":  "Seems like user is interested in getting weather of Delhi in India" }
    PLAN: { "step": "PLAN", "content":  "Lets see if we have any available tool from the list of available tools" }
    PLAN: { "step": "PLAN", "content":  "Great, we have get_weather tool available for this query." }
    PLAN: { "step": "PLAN", "content":  "I need to call get_weather tool for delhi as input for city" }
    PLAN: { "step": "TOOL", "tool":  "get_weather", "input": "delhi" }
    PLAN: { "step": "OBSERVE", "tool":  "get_weather", "output": "The temp of delhi is cloudy with 20 C" }
    PLAN: { "step": "PLAN", "content":  "Great, I got the weather info about delhi" }
    OUTPUT: { "step": "OUTPUT", "content":  "The current weather in delhi is 20 C with some cloudy sky." }
"""

print("\n\n\n")

class MyOutputFormat(BaseModel):
    step: str = Field(..., description="The ID of the step. Example: PLAN, OUTPUT, TOOL, etc")
    content: Optional[str] = Field(None, description="The optional string content for the step")
    tool: Optional[str] = Field(None, description="The ID of the tool to call.")
    input: Optional[str] = Field(None, description="The input params for the tool")

# Initialize Gemini 2.0 Flash model with JSON mode
generation_config = {
    "temperature": 0.7,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mime_type": "application/json",
}

model = genai.GenerativeModel(
    model_name="gemini-2.0-flash-exp",  # Using Gemini 2.0 Flash experimental
    generation_config=generation_config,
    system_instruction=SYSTEM_PROMPT,
)

# Initialize chat session
chat_session = model.start_chat(history=[])

while True:
    user_query = input("👉🏻 ")
    
    # Reset chat session for each new query
    chat_session = model.start_chat(history=[])
    first_message = True
    
    while True:
        try:
            # Get response from Gemini
            if first_message:
                response = chat_session.send_message(user_query)
                first_message = False
            else:
                response = chat_session.send_message("Continue with the next step based on the plan")
            
            raw_result = response.text
            
            # Parse JSON response
            try:
                parsed_result = json.loads(raw_result)
                parsed_obj = MyOutputFormat(**parsed_result)
            except json.JSONDecodeError as e:
                print(f"❌ JSON Parse Error: {e}")
                print(f"Raw response: {raw_result}")
                # Try to ask model to correct the format
                response = chat_session.send_message("Please provide the response in valid JSON format as specified")
                continue
            except Exception as e:
                print(f"❌ Validation Error: {e}")
                continue
            
            if parsed_obj.step == "START":
                print("🔥", parsed_obj.content)
                continue

            if parsed_obj.step == "TOOL":
                tool_to_call = parsed_obj.tool
                tool_input = parsed_obj.input
                print(f"🛠️  Calling: {tool_to_call}({tool_input})")

                try:
                    tool_response = available_tools[tool_to_call](tool_input)
                    print(f"🛠️  Result: {tool_response}")
                    
                    # Send tool response back to the model
                    observe_message = json.dumps({
                        "step": "OBSERVE", 
                        "tool": tool_to_call, 
                        "input": tool_input, 
                        "output": str(tool_response)
                    })
                    chat_session.send_message(f"Tool execution completed. Result: {observe_message}. Please continue with the next step.")
                except Exception as e:
                    print(f"❌ Tool Error: {e}")
                    error_message = json.dumps({
                        "step": "OBSERVE", 
                        "tool": tool_to_call, 
                        "input": tool_input, 
                        "output": f"Error: {str(e)}"
                    })
                    chat_session.send_message(f"Tool execution failed: {error_message}. Please handle this error and continue.")
                continue

            if parsed_obj.step == "PLAN":
                print("🧠", parsed_obj.content)
                continue

            if parsed_obj.step == "OUTPUT":
                print("🤖", parsed_obj.content)
                print("\n" + "="*50 + "\n")
                break
                
        except Exception as e:
            print(f"❌ Error: {e}")
            break

print("\n\n\n")