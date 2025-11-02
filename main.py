from fastapi import FastAPI, HTTPException
from src.models import Note

app = FastAPI()

notes = []

#decorator che definisce un path (endpoint) per http get method, che in questo caso esegue la funzione root quando l'utente visita la root 
@app.get("/")
def root():
    return "Welcome!"

#creo un endpoint "/items" per creare (post) un nuovo oggetto nella to-do list
#visto che passo un oggetto di tipo "Item", la funzione di post si aspetta un body con un json con text e is_done
@app.post("/note")
def create_item(item: Note):
    notes.append(item)
    return

@app.get("/notes")
def get_notes_list():
    return notes

#esempio: curl -X GET 'http://127.0.0.1:8000/items/1' 
@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int) -> Note:
    if note_id > len(notes):
        raise HTTPException(status_code=404, detail=f"Note {note_id} not found.")
    note = notes[note_id]
    return note

