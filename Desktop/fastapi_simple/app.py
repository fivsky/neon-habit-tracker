from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = FastAPI()

engine = create_engine("sqlite:///habits.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Habit(Base):
    __tablename__ = "habits"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    done = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

@app.get("/", response_class=HTMLResponse)
def read_root():
    db = SessionLocal()
    habits = db.query(Habit).all()
    db.close()
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>NEON HABIT TRACKER // 2000</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                background: radial-gradient(circle at 20% 30%, #0a0f1a, #03050a);
                font-family: 'Courier New', 'Share Tech Mono', monospace;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                position: relative;
                overflow-x: hidden;
            }

            /* сетка как в матрице */
            body::before {
                content: "";
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background-image: 
                    linear-gradient(rgba(0, 255, 255, 0.03) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(0, 255, 255, 0.03) 1px, transparent 1px);
                background-size: 40px 40px;
                pointer-events: none;
                z-index: 0;
            }

            /* неоновая рамка-пульсация */
            @keyframes pulse-border {
                0% { box-shadow: 0 0 5px #0ff, 0 0 10px #0ff, inset 0 0 5px #0ff; }
                100% { box-shadow: 0 0 20px #0ff, 0 0 30px #0ff, inset 0 0 10px #0ff; }
            }

            .container {
                position: relative;
                z-index: 2;
                width: 600px;
                background: rgba(10, 20, 30, 0.65);
                backdrop-filter: blur(12px);
                border: 2px solid #0ff;
                border-radius: 32px;
                padding: 30px 25px;
                animation: pulse-border 1.8s infinite alternate;
                transition: all 0.3s;
            }

            h1 {
                text-align: center;
                font-size: 2.8rem;
                letter-spacing: 6px;
                font-weight: bold;
                text-transform: uppercase;
                background: linear-gradient(135deg, #0ff, #f0f);
                -webkit-background-clip: text;
                background-clip: text;
                color: transparent;
                text-shadow: 0 0 8px #0ff, 0 0 20px #f0f;
                margin-bottom: 25px;
                word-break: keep-all;
            }

            .glitch {
                font-size: 0.9rem;
                text-align: center;
                color: #0ff;
                text-shadow: -2px 0 #f0f, 2px 0 #0ff;
                margin-bottom: 25px;
                letter-spacing: 2px;
            }

            .add-form {
                display: flex;
                gap: 12px;
                margin-bottom: 35px;
                flex-wrap: wrap;
            }

            input {
                flex: 1;
                background: rgba(0, 0, 0, 0.7);
                border: 1.5px solid #0ff;
                padding: 12px 16px;
                font-family: monospace;
                font-size: 1rem;
                color: #0ff;
                outline: none;
                border-radius: 60px;
                letter-spacing: 1px;
                transition: 0.2s;
            }

            input:focus {
                border-color: #f0f;
                box-shadow: 0 0 12px #f0f;
            }

            button {
                background: rgba(0, 255, 255, 0.15);
                border: 1.5px solid #0ff;
                padding: 12px 24px;
                font-family: monospace;
                font-weight: bold;
                font-size: 1rem;
                color: #0ff;
                border-radius: 60px;
                cursor: pointer;
                backdrop-filter: blur(4px);
                transition: 0.25s;
                text-transform: uppercase;
                letter-spacing: 2px;
            }

            button:hover {
                background: #0ff;
                color: #000;
                box-shadow: 0 0 20px #0ff;
                text-shadow: none;
                border-color: #fff;
            }

            ul {
                list-style: none;
                margin-top: 10px;
            }

            li {
                background: rgba(0, 20, 30, 0.55);
                backdrop-filter: blur(4px);
                margin: 14px 0;
                padding: 14px 18px;
                border-radius: 60px;
                display: flex;
                align-items: center;
                gap: 15px;
                border-left: 5px solid #0ff;
                transition: 0.2s;
                word-break: break-word;
            }

            li:hover {
                border-left-color: #f0f;
                background: rgba(0, 255, 255, 0.1);
                transform: translateX(6px);
            }

            .habit-name {
                flex: 1;
                font-size: 1.2rem;
                font-weight: bold;
                color: #b3f0ff;
                text-shadow: 0 0 3px #0ff;
            }

            .done .habit-name {
                text-decoration: line-through;
                color: #7f8fa4;
                text-shadow: none;
            }

            .actions {
                display: flex;
                gap: 12px;
            }

            .actions a {
                text-decoration: none;
                padding: 6px 14px;
                border-radius: 60px;
                font-size: 0.75rem;
                font-weight: bold;
                letter-spacing: 1px;
                transition: 0.2s;
                text-transform: uppercase;
                background: rgba(0, 0, 0, 0.6);
                backdrop-filter: blur(2px);
            }

            .done-btn {
                border: 1px solid #0ff;
                color: #0ff;
            }
            .done-btn:hover {
                background: #0ff;
                color: #000;
                box-shadow: 0 0 12px #0ff;
            }

            .delete-btn {
                border: 1px solid #f66;
                color: #f66;
            }
            .delete-btn:hover {
                background: #f66;
                color: #000;
                box-shadow: 0 0 12px #f66;
            }

            .footer-stats {
                margin-top: 30px;
                text-align: center;
                font-size: 0.7rem;
                color: #0ff;
                opacity: 0.6;
                border-top: 1px dashed #0ff;
                padding-top: 16px;
                letter-spacing: 1px;
            }

            @keyframes flicker {
                0% { opacity: 0.7; text-shadow: 0 0 2px #0ff; }
                100% { opacity: 1; text-shadow: 0 0 12px #0ff; }
            }
            .glitch {
                animation: flicker 1.2s infinite alternate;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>◢ HABIT//TRACKER ◣</h1>
            <div class="glitch">>_ SYSTEM READY // ENTER ROUTINE</div>

            <div class="add-form">
                <form action="/add" method="post" style="display: flex; gap: 12px; width: 100%;">
                    <input type="text" name="name" placeholder="[ new_habit.exe ]" required>
                    <button type="submit">+ UPLOAD</button>
                </form>
            </div>

            <ul>
    """
    
    for h in habits:
        done_class = "done" if h.done else ""
        html += f"""
        <li class="{done_class}">
            <span class="habit-name">{h.name}</span>
            <div class="actions">
        """
        if not h.done:
            html += f'<a href="/done/{h.id}" class="done-btn">✓ DONE</a>'
        html += f'<a href="/delete/{h.id}" class="delete-btn">✗ KILL</a>'
        html += """
            </div>
        </li>
        """
    
    html += """
            </ul>
            <div class="footer-stats">
                [ NEURAL INTERFACE v2.0 ] // DISCIPLINE = POWER
            </div>
        </div>
    </body>
    </html>
    """
    return html

@app.post("/add")
def add_habit(name: str = Form(...)):
    db = SessionLocal()
    habit = Habit(name=name)
    db.add(habit)
    db.commit()
    db.close()
    return "OK"

@app.get("/done/{habit_id}")
def mark_done(habit_id: int):
    db = SessionLocal()
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if habit:
        habit.done = True
        db.commit()
    db.close()
    return "OK"

@app.get("/delete/{habit_id}")
def delete_habit(habit_id: int):
    db = SessionLocal()
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if habit:
        db.delete(habit)
        db.commit()
    db.close()
    return "OK"