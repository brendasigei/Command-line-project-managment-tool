"""One function for each CLI command."""

from models import Project, Task, User

from .helpers import ensure_unique, get_project, get_task, get_user, print_table


def add_user(args):
    ensure_unique(User.find_by_name(args.name), "User")
    user = User.create(args.name, args.email)
    print(f"Added user {user}")


def list_users(args):
    print_table(["ID", "Name", "Email", "Projects"],
                [(u.id, u.name, u.email, len(u.projects())) for u in User.all()])


def update_user(args):
    user = get_user(args.name)
    if args.new_name is not None:
        ensure_unique(User.find_by_name(args.new_name), "User", user)
        user.name = args.new_name
    if args.email is not None:
        user.email = args.email
    print(f"Updated user {user}")


def add_project(args):
    user = get_user(args.user)
    ensure_unique(Project.find_by_title(args.title), "Project")
    project = Project.create(args.title, user.id, args.description, args.due_date)
    print(f"Added project {project} for {user.name}")


def list_projects(args):
    projects = get_user(args.user).projects() if args.user else Project.all()
    if args.search:
        word = args.search.lower()
        projects = [p for p in projects
                    if word in p.title.lower() or word in p.description.lower()]
    print_table(
        ["ID", "Title", "Owner", "Description", "Due date"],
        [(p.id, p.title, User.find_by_id(p.user_id).name, p.description,
          p.due_date) for p in projects])


def update_project(args):
    project = get_project(args.title)
    if args.new_title is not None:
        ensure_unique(Project.find_by_title(args.new_title), "Project", project)
        project.title = args.new_title
    if args.description is not None:
        project.description = args.description
    if args.due_date is not None:
        project.due_date = args.due_date
    print(f"Updated project {project}")


def add_task(args):
    project = get_project(args.project)
    ensure_unique(project.find_task(args.title), "Task")
    user_ids = [get_user(args.assigned_to).id] if args.assigned_to else []
    task = Task.create(args.title, project.id, assigned_to=user_ids)
    print(f"Added task {task} to {project.title}")


def list_tasks(args):
    rows = []
    for task in get_project(args.project).tasks():
        names = ", ".join(user.name for user in
                          (User.find_by_id(i) for i in task.assigned_to)
                          if user is not None)
        rows.append((task.id, task.title, task.status, names))
    print_table(["ID", "Title", "Status", "Assigned to"], rows)


def update_task(args):
    project = get_project(args.project)
    task = get_task(args.project, args.title)
    if args.new_title is not None:
        ensure_unique(project.find_task(args.new_title), "Task", task)
        task.title = args.new_title
    if args.status is not None:
        task.status = args.status
    print(f"Updated task {task}")


def assign_task(args):
    task = get_task(args.project, args.title)
    user = get_user(args.user)
    task.assign(user.id)
    print(f"Assigned {user.name} to {task.title}")


def complete_task(args):
    task = get_task(args.project, args.title)
    task.complete()
    print(f"Completed task {task}")
