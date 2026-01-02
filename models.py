from pydantic import BaseModel,Field

class Ticketcreate(BaseModel):
    title: str = Field(..., min_length=5,max_length=100)
    descrition:str = Field(...,min_length=5,max_length=1000)

class Ticket(Ticketcreate):
    id: int
    ai_reply: str | None =None