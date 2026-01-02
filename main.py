from fastapi import FastAPI
import os 
from dotenv import load_dotenv

from models import Ticketcreate,Ticket
from service import AIservice

load_dotenv()


AIservice=AIservice()


app = FastAPI(title= "AI App")

@app.get("/health")
def health():
    return{"msg":"backend is running"}

tickets_db=[]
@app.post("/tickets")
def tickets(ticket:Ticketcreate):
    tickets_id=len(tickets_db) +1
    prompt=f"""
    you are a support agent,given a problem by user you should answer it politely, clearly and consisely.

    user query:
    title:{ticket.title}
    description: {ticket.descrition} 
    """
    response=AIservice.generate_reply(prompt)
    new_ticket=Ticket(
        title=ticket.title,
        description=ticket.descrition,
        id=tickets_id,
        ai_reply=response)
    tickets_db.append(new_ticket)
    return{
        "msg":"ticket created susscessfully",
        "ticket":new_ticket
    }

@app.get("/tickets")   
def tickets():
    return tickets_db