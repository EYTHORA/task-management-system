import uuid
from datetime import datetime
from typing import List, Optional
from enum import Enum
from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field

app = FastAPI(
    title="Task Management System",
    description="Sistem manajemen tugas sederhana dan andal untuk seleksi backend engineer."
)

# 1. Validasi Level Prioritas Menggunakan Enum
class PriorityLevel(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

# 2. Skema Validasi Input (Memastikan title tidak kosong)
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Judul tugas tidak boleh kosong")
    description: Optional[str] = None
    category: str = Field(..., min_length=1, description="Kategori tidak boleh kosong")
    priority: PriorityLevel
    deadline: datetime

# 3. Skema Output Data (Hasil yang dikembalikan ke user)
class TaskResponse(TaskCreate):
    id: str
    createdAt: datetime
    updatedAt: datetime

# 4. Penyimpanan Data Sementara di Memori (In-Memory Database)
db_tasks: List[TaskResponse] = []

# --- ENDPOINTS API ---

# POST /tasks : Membuat tugas baru
@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    now = datetime.now()
    new_task = TaskResponse(
        id=str(uuid.uuid4()),
        createdAt=now,
        updatedAt=now,
        **payload.model_dump()
    )
    db_tasks.append(new_task)
    return new_task

# GET /tasks : Mengambil semua tugas dengan fitur Filter dan Sorting
@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks(
    category: Optional[str] = None,
    priority: Optional[PriorityLevel] = None,
    start_deadline: Optional[datetime] = None,
    end_deadline: Optional[datetime] = None,
    sort_by: Optional[str] = Query(None, description="Urutkan berdasarkan: 'createdAt', 'priority', atau 'deadline'"),
    order: str = Query("asc", description="Arah urutan: 'asc' atau 'desc'")
):
    results = db_tasks

    # Proses Filtering
    if category:
        results = [t for t in results if t.category.lower() == category.lower()]
    if priority:
        results = [t for t in results if t.priority == priority]
    if start_deadline:
        results = [t for t in results if t.deadline >= start_deadline]
    if end_deadline:
        results = [t for t in results if t.deadline <= end_deadline]

    # Proses Sorting
    if sort_by in ["createdAt", "priority", "deadline"]:
        reverse_order = True if order.lower() == "desc" else False
        results = sorted(results, key=lambda x: getattr(x, sort_by), reverse=reverse_order)

    return results

# GET /tasks/:id : Mengambil satu detail tugas spesifik
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: str):
    for task in db_tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task does not exist.")

# PUT /tasks/:id : Mengubah data tugas yang sudah ada
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: str, payload: TaskCreate):
    for index, task in enumerate(db_tasks):
        if task.id == task_id:
            updated_task = TaskResponse(
                id=task.id,
                createdAt=task.createdAt,
                updatedAt=datetime.now(),
                **payload.model_dump()
            )
            db_tasks[index] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Task does not exist.")

# DELETE /tasks/:id : Menghapus tugas
@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: str):
    for index, task in enumerate(db_tasks):
        if task.id == task_id:
            db_tasks.pop(index)
            return {"status": "success", "message": "Task deleted successfully."}
    raise HTTPException(status_code=404, detail="Task does not exist.")
