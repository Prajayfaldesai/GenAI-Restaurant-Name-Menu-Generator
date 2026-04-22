from langchain import OpenAI
from secret_key import openai_api_key

import os
os.environ['OPENAI_API_KEY'] = openai_api_key

llm= OpenAI(temperature=0.6)

def generate_restaurant_name_items(cuisine):
    from langchain.prompt import PromptTemplate

    prompt_template_name = PromptTemplate(
        input_variables=['cuisine'],
        template="I want to open a restaurant for {cuisine} food. suggest a fency name for this.")

    prompt_template = PromptTemplate()


    #chain 2

    prompt_template_items=prompt_template(
        input_variables=['restaurant_name'],
        template="""suggest some manu items for {restaurant_name} food. suggest a fency name for this."""
    )
    food_items_chian= LLMChain(llm=llm,prompt_template=prompt_template_items)

    chain= SequentialChain(
        chains=[food_items_chian],
        input_variables=['cuisine'],
        output_variables=['restaurant_name']
    )

    response= chain({'cuisine':cuisine})

    return response

if __name__ == '__main__':
    print(generate_restaurant_name_items("Italian"))


