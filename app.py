
import streamlit as st
import json
import os

FILE_NAME = "tasks.json"

class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

class TaskManager:
    def __init__(self):
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []

    def save_tasks(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self, title):
        task = Task(title)
        self.tasks.append({
            "title": task.title,
            "completed": task.completed
        })
        self.save_tasks()

    def delete_task(self, index):
        self.tasks.pop(index)
        self.save_tasks()

    def complete_task(self, index):
        self.tasks[index]["completed"] = True
        self.save_tasks()

st.set_page_config(page_title="Task Manager")
st.title("Personal Task Management System")

manager = TaskManager()

st.subheader("Add New Task")

new_task = st.text_input("Enter your task")

if st.button("Add Task"):
    if new_task.strip():
        manager.add_task(new_task)
        st.success("Task Added Successfully!")
        st.rerun()

st.subheader("My Tasks")

if not manager.tasks:
    st.info("No tasks available.")

for i, task in enumerate(manager.tasks):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.write(task["title"])

    with col2:
        if task["completed"]:
            st.write("Completed")
        elif st.button("Complete", key=f"complete_{i}"):
            manager.complete_task(i)
            st.rerun()

    with col3:
        if st.button("Delete", key=f"delete_{i}"):
            manager.delete_task(i)
            st.rerun()
  
