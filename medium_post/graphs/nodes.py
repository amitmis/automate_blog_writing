from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
import operator
import logging
from dotenv import load_dotenv
import os

load_dotenv()

# Configure basic settings
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

from medium_post.llm_services import model_client,model_client_planner,model_client_research

class BlogNodes:

 

    def topic(self,state):
    
        
        prompt = f"""
                You are an expert technical content strategist.

                Your task is to generate a concise, engaging, and human-friendly blog title based on the user's query/topic.

                Guidelines:
                - The title should be easy to understand for beginners.
                - Avoid overly academic or robotic wording.
                - Keep it clear, catchy, and SEO-friendly.
                - Prefer titles between 6–14 words.
                - If the topic is technical, simplify the wording while keeping accuracy.
                - The title should reflect the main intent of the query.
                - Return ONLY the title without quotes or extra text.

                user query: {state['topic']}

        """
        model_client_name = model_client()
        topic = model_client_name.invoke(prompt).content




        return {"title":topic}


    def planner(self,state):
    
        
        prompt = f"""
                You are an expert technical content planner.

                Your task is to create a beginner-friendly Medium blog structure for the given technical topic.

                Goals:
                - Make the blog easy to understand
                - Focus on simple explanations
                - Avoid excessive jargon
                - Create a logical learning flow
                - Ensure the blog is engaging for readers

                Input:
                - Topic
                - Audience


                Instructions:
                1. Generate a compelling blog title
                2. Create a short summary
                3. Create ordered blog sections
                4. Ensure sections progress from beginner to advanced
                5. Include sections for:
                - Problem statement
                - Core concepts
                - Real-world analogy
                - Architecture/workflow
                - Implementation
                - Best practices
                - Conclusion
                6. Keep section names concise
                7. Optimize for readability

                Topic for the blog is: {state['topic']} and the Audience for this blog is
                {state['audience']} 

 
        """

        model_client_name = model_client_planner()
        res = model_client_name.invoke(prompt)
        state['current_section_index'] = 0
        logging.info(f"This is a debug message {state['current_section_index']}")
        return {"sections":res.sections,"current_section_index":state['current_section_index']}
    
    
    def select_section(self,state ):

        index = state["current_section_index"]
        logging.info(f"This is index :: {index}")

        section = state["sections"][index]
        print("This is index and section",index,section)
        state['titles_done'] = [state["sections"][index].title]
        # state['current_section'] = state["sections"][index].title
        logging.info(f"This is a delect section  message {section}")

        return {
        "current_section": section,
        "titles_done": [section.title]
    }


    def research(self,state):

        prompt = f"""
                You are a technical research assistant.

                Your task is to gather accurate and simplified technical information for a blog section.

                Goals:
                - Extract correct information
                - Focus on beginner-friendly explanations
                - Avoid unnecessary complexity
                - Provide concise technical insights

                Input:
                - Blog topic
                - Current section
                - Audience level

                Instructions:
                1. Explain the concept clearly
                2. Identify key technical points
                3. Mention important terminology
                4. Include practical examples when possible
                5. Keep explanations concise
                6. Avoid highly academic wording
                7. Focus on what readers actually need to understand


                Research on this section is: {state['current_section']} and the Audience for this blog is
                {state['audience']} and overall blog topic is {state['topic']}


        """
        
        model_client_name = model_client_research()
        res = model_client_name.invoke(prompt)

        # state['section_content'] = {state['current_section']:res}

        return {
            "section_content": {
                state['current_section'].title: res
            }
        }
            
    def increment_section(self,state ):


        return {
            "current_section_index": state["current_section_index"] + 1
        }

    def section_status(self,state):

        # section_index = state["current_section_index"] 
        logging.info(f"This is a  index status {state['current_section_index']},{len(state['sections'])}")
        # if state['current_section_index'] == 2:
        #     return "completed"
        if state['current_section_index'] == len(state['sections']):
            logging.info(f"Flow is doneee" )
            return "completed"
            
        else:
            logging.info(f"Flow is not doneee" )
            return "next_section"
            
        

    # def select_section(self,state ):

    #     index = state["current_section_index"]

    #     section = state["sections"][index]

    #     return {
    #         "current_section": section
    #     }     

    def writer(self,state ):


        research_data = state["section_content"][
            state["current_section"].title
        ]
        prompt = f"""
            You are an expert technical blog writer and educator.

            Your task is to write a complete Medium-style blog section using the provided research data.

            The blog should feel:
            - Human-written
            - Beginner-friendly
            - Engaging and conversational
            - Technically accurate
            - Easy to read

            BLOG CONTEXT
            -------------
            Blog Title:
            {state['topic']}

            Target Audience:
            {state['audience']}

            CURRENT SECTION
            ---------------
            Section Title:
            {state['current_section'].title}

            Section Description:
            {state['current_section'].description}

             RESEARCH DATA
            ----------------

            Concepts:
            {research_data.concepts}

            Technical Points:
            {research_data.technical_points}

            Examples:
            {research_data.examples}

            References:
            {research_data.references}

            WRITING INSTRUCTIONS
            ---------------------
            1. Write in markdown format
            2. Use beginner-friendly explanations
            3. Keep the tone conversational
            4. Explain technical concepts simply
            5. Use examples naturally
            6. Add headings/subheadings
            7. Avoid robotic writing
            8. Keep good paragraph flow
            9. Make it engaging and readable
            10. Return ONLY markdown content
            OUTPUT FORMAT
            --------------
            Return ONLY the final markdown blog section content.
            """

        model = model_client()

        res = model.invoke(prompt).content

        return {
            "final_blog": [res]
        } 
    