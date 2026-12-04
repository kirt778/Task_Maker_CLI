'''import sys
import json
import datetime
import os

#Loading Tasks
file = 'tasks.json'
def load_tasks():
    if not os.path.exists(file):
        return []                       # file gets created on first save
    try:
        with open(file, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: tasks.json is corrupted.")
        sys.exit(1)

#Saving Tasks
def save_tasks(tasks):
    with open(file, 'w') as f:
        json.dump(tasks, f, indent=2)

#now
def now():
    return datetime.datetime.now().isoformat(timespec='seconds')
def propernow():
    return datetime.datetime.now().strftime("%d %b %Y, %I:%M %p")   # '04 Dec 2026, 08:43 PM'


#add task
def add_task(desc):
    x = load_tasks()
    new_id = max([i['id'] for i in x], default=0) + 1
    
    save_tasks(x.append({
        'id': new_id,
        'description': desc,
        'status':'todo',
        'created_at': now(),
        'modified_at': now(),
        'starttodo':None,
        'endtodo':None
    }))
    return x
#print(add_task("testing a task"))

def find_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None

def delete_tasks(id):
    x = load_tasks()
    for i in x:
        if i['id']==id:
            x.remove(i)
            d = i['description']
    save_tasks(x)
    
    return f'Deleted ID:{i} Description:{d} Successfully'

def update_task(id, new_desc):
    x = load_tasks()
    task = find_task(x, id)
    if task:
        task['description'] = new_desc
        task['modified_at'] = now()
        save_tasks(x)
        return f'Updated ID:{id} Description:{new_desc} Successfully'
    else:
        return f'Task with ID {id} not found.'
show_tasks = load_tasks()
def main():
    if len(sys.argv)!=2 or sys.argv[1] not in ['add', 'delete', 'update', 'todo', 'done', 'notdone', 'inprogress', "starttodo", "endtodo"]:
        print("Usage: python main.py <command> [<args>]")
        sys.exit(1)
    if sys.argv[1] == 'add':
        if len(sys.argv)!=3:
            print("Usage: python main.py add <description>")
            sys.exit(1)
        desc = sys.argv[2]
        result = add_task(desc)
        print(result)
    elif sys.argv[1] == 'delete':
        if len(sys.argv)!=3:
            print("Usage: python main.py delete <task_id>")
            sys.exit(1)
        id = sys.argv[2]
        print(delete_tasks(id))
    elif sys.argv[1] == 'update':
        if len(sys.argv)!=4:
            print("Usage: python main.py update <task_id> <description>")
            sys.exit(1)
        id = sys.argv[2]
        desc = sys.argv[3]
        print(update_task(id, desc))
    elif sys.argv[1]=='todo':
        if len(sys.argv)!=3:
            print("Usage: python main.py todo")
            sys.exit(1)
        x = load_tasks()
        for i in x:
            if i['status']=='todo':
                print(f"ID:{i['id']} Description:{i['description']} Created At:{i['created_at']} Modified At:{i['modified_at']}")
    elif sys.argv[1]=='done':
        if len(sys.argv)!=3:
            print("Usage: python main.py done")
            sys.exit(1)
        x = load_tasks()
        for i in x:
            if i['status']=='done':
                print(f"ID:{i['id']} Description:{i['description']} Created At:{i['created_at']} Modified At:{i['modified_at']}")
    elif sys.argv[1]=='notdone':
        if len(sys.argv)!=3:
            print("Usage: python main.py notdone")
            sys.exit(1)
        x = load_tasks()
        for i in x:
            if i['status']!='in-progress' and i['status']!='done':
                print(f"ID:{i['id']} Description:{i['description']} Created At:{i['created_at']} Modified At:{i['modified_at']}")
    elif sys.argv[1]=='inprogress':
        if len(sys.argv)!=3:
            print("Usage: python main.py inprogress")
            sys.exit(1)
        x = load_tasks()
        for i in x:
            if i['status']=='in-progress':
                print(f"ID:{i['id']} Description:{i['description']} Created At:{i['created_at']} Modified At:{i['modified_at']}")
    elif sys.argv[1]=='starttodo':
        if len(sys.argv)!=3:
            print("Usage: python main.py starttodo <task_id>")
            sys.exit(1)
        id = sys.argv[2]
        x = load_tasks()
        task = find_task(x, id)
        if task:
            task['starttodo'] = now()
            task['status'] = 'in-progress'
            save_tasks(x)
            print(f"Task ID:{id} started at {task['starttodo']}")
        else:
            print(f"Task with ID {id} not found.")
    elif sys.argv[1]=='endtodo':
        if len(sys.argv)!=3:
            print("Usage: python main.py endtodo <task_id>")
            sys.exit(1)
        id = sys.argv[2]
        x = load_tasks()
        task = find_task(x, id)
        if task:
            if task['status'] != 'in-progress':
                print(f"Task ID:{id} is not in progress. Cannot end it.")
                sys.exit(1)
            else:
                task['endtodo'] = now()
                task['status'] = 'done'
                save_tasks(x)
                print(f"Task ID:{id} ended at {task['endtodo']}")
        else:
            print(f"Task with ID {id} not found.")

main()
'''
import sys
import json
import datetime
import os

file = 'tasks.json'


def load_tasks():
    if not os.path.exists(file):
        return []
    try:
        with open(file, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: tasks.json is corrupted.")
        sys.exit(1)


def save_tasks(tasks):
    with open(file, 'w', encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def now():
    return datetime.datetime.now().isoformat(timespec='seconds')


def propernow():
    return datetime.datetime.now().strftime("%d %b %Y, %I:%M %p")


def add_task(desc):
    tasks = load_tasks()
    new_id = max((t.get('id', 0) for t in tasks if isinstance(t, dict)), default=0) + 1
    timestamp = now()

    tasks.append({
        'id': new_id,
        'description': desc,
        'status': 'todo',
        'created_at': timestamp,
        'modified_at': timestamp,
        'starttodo': None,
        'endtodo': None
    })
    save_tasks(tasks)
    return tasks


def find_task(tasks, task_id):
    for t in tasks:
        if t.get("id") == task_id:
            return t
    return None


def parse_id(raw_id):
    try:
        return int(raw_id)
    except ValueError:
        print(f"Error: task_id '{raw_id}' must be an integer.")
        sys.exit(1)


def delete_tasks(task_id):
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        if t.get('id') == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            return f"Deleted ID:{task_id} Description:{removed.get('description')} Successfully"
    return f"Task with ID {task_id} not found."


def update_task(task_id, new_desc):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task:
        task['description'] = new_desc
        task['modified_at'] = now()
        save_tasks(tasks)
        return f"Updated ID:{task_id} Description:{new_desc} Successfully"
    return f"Task with ID {task_id} not found."


def print_tasks(tasks):
    for t in tasks:
        print(
            f"ID:{t['id']} Description:{t['description']} "
            f"Status:{t['status']} Created At:{t['created_at']} Modified At:{t['modified_at']}"
        )


def main():
    valid_commands = [
        'add', 'delete', 'update', 'todo', 'done',
        'notdone', 'inprogress', 'starttodo', 'endtodo'
    ]
    if len(sys.argv) < 2 or sys.argv[1] not in valid_commands:
        print("Usage: python3 main.py <command> [<args>]")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == 'add':
        if len(sys.argv) != 3:
            print("Usage: python3 main.py add <description>")
            sys.exit(1)
        print(add_task(sys.argv[2]))

    elif cmd == 'delete':
        if len(sys.argv) != 3:
            print("Usage: python3 main.py delete <task_id>")
            sys.exit(1)
        print(delete_tasks(parse_id(sys.argv[2])))

    elif cmd == 'update':
        if len(sys.argv) != 4:
            print("Usage: python3 main.py update <task_id> <description>")
            sys.exit(1)
        print(update_task(parse_id(sys.argv[2]), sys.argv[3]))

    elif cmd in ('todo', 'done', 'notdone', 'inprogress'):
        if len(sys.argv) != 2:
            print(f"Usage: python3 main.py {cmd}")
            sys.exit(1)
        tasks = load_tasks()
        if cmd == 'todo':
            filtered = [t for t in tasks if t.get('status') == 'todo']
        elif cmd == 'done':
            filtered = [t for t in tasks if t.get('status') == 'done']
        elif cmd == 'notdone':
            filtered = [t for t in tasks if t.get('status') not in ('in-progress', 'done')]
        else:
            filtered = [t for t in tasks if t.get('status') == 'in-progress']
        print_tasks(filtered)

    elif cmd == 'starttodo':
        if len(sys.argv) != 3:
            print("Usage: python3 main.py starttodo <task_id>")
            sys.exit(1)
        task_id = parse_id(sys.argv[2])
        tasks = load_tasks()
        task = find_task(tasks, task_id)
        if task:
            task['starttodo'] = now()
            task['status'] = 'in-progress'
            task['modified_at'] = now()
            save_tasks(tasks)
            print(f"Task ID:{task_id} started at {task['starttodo']}")
        else:
            print(f"Task with ID {task_id} not found.")

    elif cmd == 'endtodo':
        if len(sys.argv) != 3:
            print("Usage: python3 main.py endtodo <task_id>")
            sys.exit(1)
        task_id = parse_id(sys.argv[2])
        tasks = load_tasks()
        task = find_task(tasks, task_id)
        if task:
            if task.get('status') != 'in-progress':
                print(f"Task ID:{task_id} is not in progress. Cannot end it.")
                sys.exit(1)
            task['endtodo'] = now()
            task['status'] = 'done'
            task['modified_at'] = now()
            save_tasks(tasks)
            print(f"Task ID:{task_id} ended at {task['endtodo']}")
        else:
            print(f"Task with ID {task_id} not found.")


if __name__ == "__main__":
    main()