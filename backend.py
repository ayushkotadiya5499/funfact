from langchain_perplexity.chat_models import ChatPerplexity
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()


api_key=os.getenv("OPENAI_API_KEY") 

model=ChatPerplexity(api_key=api_key,temperature=0)

parser=StrOutputParser()

prompt=PromptTemplate(template="""
give me top 3 key features of {product} in bullet points.
                      """)

chain=prompt|model|parser


'''x=chain.invoke({"product":"iphone 14 pro"})

print(x)'''