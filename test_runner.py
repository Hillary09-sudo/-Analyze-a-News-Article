from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks

print('Adding tasks...')
add_task('Groceries', 'Buy milk and eggs', '2026-06-01')
add_task('Read', 'Read chapter 4', '2026-06-02')
add_task('Exercise', '30 minutes run', '2026-06-03')

print()
print('Current pending tasks:')
view_pending_tasks()

print()
print('Marking task 2 complete...')
mark_task_as_complete(2)

print()
print('Pending tasks after update:')
view_pending_tasks()

print()
print('Progress:')
print(calculate_progress(), '%')

print()
print('All tasks list:')
for i, t in enumerate(tasks, 1):
    print(i, t)
