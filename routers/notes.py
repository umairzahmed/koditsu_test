from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from models import Note

router = APIRouter()


class NoteCreate(BaseModel):
    title: str
    content: str
    tags: List[str] = []


class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[List[str]] = None


@router.post("/", response_model=Note, status_code=201)
async def create_note(payload: NoteCreate):
    note = Note(**payload.dict())
    await note.insert()
    return note


@router.get("/search", response_model=List[Note])
async def search_notes(q: str = Query(..., min_length=1)):
    notes = await Note.find({"$text": {"$search": q}}).to_list()
    return notes


@router.get("/", response_model=List[Note])
async def list_notes(page: int = 1, size: int = 10):
    skip = page * size
    notes = (
        await Note.find_all()
        .sort("created_at")
        .skip(skip)
        .limit(size)
        .to_list()
    )
    return notes


@router.get("/{note_id}", response_model=Note)
async def get_note(note_id: str):
    note = await Note.get(note_id)
    if not note:
        return {"error": "not found"}
    return note


@router.patch("/{note_id}", response_model=Note)
async def update_note(note_id: str, payload: NoteUpdate):
    note = await Note.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    update_data = payload.dict(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()
    await note.update({"$set": update_data})
    return await Note.get(note_id)


@router.delete("/{note_id}", status_code=204)
async def delete_note(note_id: str):
    note = await Note.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    await note.delete()
