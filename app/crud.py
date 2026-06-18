from app.db import get_conn

# USERS
def create_user(name: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
    return cur.lastrowid

def list_users():
    conn = get_conn()
    return conn.execute("SELECT * FROM users").fetchall()

# PROJECTS
def create_project(name: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO projects (name) VALUES (?)", (name,))
    conn.commit()
    return cur.lastrowid

# TASKS
def create_task(title, status, user_id, project_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (title, status, user_id, project_id) VALUES (?, ?, ?, ?)",
        (title, status, user_id, project_id),
    )
    conn.commit()
    return cur.lastrowid

def list_tasks_joined():
    conn = get_conn()
    query = """
    SELECT tasks.id, tasks.title, tasks.status,
           users.name as user_name,
           projects.name as project_name
    FROM tasks
    LEFT JOIN users ON tasks.user_id = users.id
    LEFT JOIN projects ON tasks.project_id = projects.id
    """
    return conn.execute(query).fetchall()

def tasks_cte():
    conn = get_conn()
    query = """
    WITH task_counts AS (
        SELECT user_id, COUNT(*) as cnt
        FROM tasks
        GROUP BY user_id
    )
    SELECT users.name, task_counts.cnt
    FROM users
    LEFT JOIN task_counts ON users.id = task_counts.user_id
    """
    return conn.execute(query).fetchall()
