import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

st.set_page_config(page_title="Smart Diet Assistant", page_icon="🥗")
st.title("🥗 Smart Diet Assistant")
st.subheader("Personalized recipes based on your goals and fridge!")

with st.sidebar:
    st.header("Your Diet Goals")
    calories = st.number_input("Daily Calorie Target", value=1400, min_value=1000, max_value=3000)
    protein = st.number_input("Daily Protein Target (g)", value=120, min_value=50, max_value=300)
    restrictions = st.text_input("Dietary Restrictions", placeholder="e.g. no beef, vegetarian")

st.header("What's in your fridge?")
fridge_items = st.text_area("List your ingredients", placeholder="e.g. chicken breast, broccoli, eggs, greek yogurt")

col1, col2 = st.columns(2)

with col1:
    if st.button("🍳 Get Recipe Ideas", use_container_width=True):
        if fridge_items:
            with st.spinner("Thinking up recipes..."):
                prompt = ChatPromptTemplate.from_template("""
                You are a nutrition-focused chef. Based on these ingredients: {ingredients}
                
                Create 2-3 recipe ideas that meet these goals:
                - Daily calories: {calories} kcal
                - Daily protein: {protein}g
                - Restrictions: {restrictions}
                
                For each recipe provide:
                - Recipe name
                - Estimated calories and protein
                - Simple instructions (max 5 steps)
                - Prep time
                """)
                chain = prompt | llm
                response = chain.invoke({
                    "ingredients": fridge_items,
                    "calories": calories,
                    "protein": protein,
                    "restrictions": restrictions if restrictions else "none"
                })
                st.success("Here are your recipe ideas!")
                st.write(response.content)
        else:
            st.warning("Please add your fridge ingredients first!")

with col2:
    if st.button("🛒 Get Shopping List", use_container_width=True):
        with st.spinner("Building your shopping list..."):
            prompt = ChatPromptTemplate.from_template("""
            You are a nutrition expert and meal planner.
            
            Diet goals: {calories} calories/day, {protein}g protein/day
            Restrictions: {restrictions}
            Already have: {ingredients}
            
            Create a weekly shopping list of staples to always have that:
            1. Supports the calorie and protein goals
            2. Enables quick easy meals (under 15 min)
            3. Fills gaps in what they already have
            
            Format as categories: Proteins, Vegetables, Dairy, Pantry Staples
            """)
            chain = prompt | llm
            response = chain.invoke({
                "ingredients": fridge_items if fridge_items else "nothing currently",
                "calories": calories,
                "protein": protein,
                "restrictions": restrictions if restrictions else "none"
            })
            st.success("Your regular shopping list!")
            st.write(response.content)