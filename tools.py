from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#format to send tool's information to the llm

#TOOLS = [{},{},{}]

TOOLS = [

    #only one tool as of now, but can add more tools in the future
    {
        "type":"function",
        "function":{
            "name":"get_current_time",
            "description":"Get the current date and time in YYYY-MM-DD HH:MM:SS format.",
            "parameters": {
                "type":"object",
                "properties":{
                    # "city":{
                    #    "type":"string",
                    #    "description":"The name of the city to get the current time for."
                    }
            }
        }
    },
]