## Yummy Eats 
Yummy eats is s single-recipe finder that helps people decide what to cook based on nutrition and diet goals (protein, carbs, fiber, vegetarian and vegan). Users can also add their own reciped by hand or thorught and AI machine that drafts a recipe for them to review.
https://github.com/aansong07/Final-Project 

## 1. System Architecure and Tech Stack
Frontend   | HTML, CSS, JavaScript
Backend    | Python, Flask REST API on "localhost: 5004"
Database   | SQLite (recipes.db)
Ai Service | OpenAI -gpt-40-mini-, Pydantic

## 2. Key Features & API Summary
                      _Core Workflow_ 
- Pick one or more filters. Click filter again to turn off or use "clear filters
- Shows a count of recipes based on filters pressed
- Add a recipe with name, prep minutes, tags, ingredients, and steps 
- Delete a recipe from its card
- Draft with AI: put a recipe description in the review, edit and save
- data persists across server restarts 

REST ENDPOINTS
Method | Path               | Success | Errors 
GET    | /api/recipes       | 200     | 500
GET    | /api/recipes/<id>  | 200     | 404
POST   | /api/recipes       | 201     | 400
PUT    | /api/recipes/<id>  | 200     | 400, 404
DELETE | /api/recipes/<id>  | 204     | 404
POST   | /api/recipes       | 200     | 400, 502, 503

## 3. How to Run Locally 
1. Clone the repo
    git clone https://github.com/aansong07/<your-repo-name>.git
2. Create and activite the environment 
    pythong -m venv .venv
3. Install dependencies 
    pip install -r requirments.txt (flask, openai, pydantic, pythong dotenv)
4. Configure the environment 
    cp .env.example .env
5. Initialize the database
6. Start the Server 
    py app.py
    open http://localhost:5004

## 4. AI-Assisted Engineering Reflection
    - AI helped greatly in scaffolding and debugging the most 
    - One main bug that I had was in Sprint 3. Copilot had loaded the backend code, however the frotend still hadn't matched up with the new AI-capibilities. I got it when I opened the localhost and realized that in my form options there was no option to use AI. 
    - Yummy Eats started as a static, single-page recipe finder built with plain HTML, CSS, and JavaScript. The recipes lived in a recipes.js array, and filter state was kept in a JS variable. I then added the Flask backend with REST routes. It stored the recipes in a Python list, then moved them into SQLite. That change let added or deleted recipes survive server restarts. The frontend switched to fetch() for all data; the recipes.js file was removed. The final stage was the AI Recipe Drafter.
    - https://yummy-eats-ae8z.onrender.com/ 