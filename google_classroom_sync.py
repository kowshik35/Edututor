# Milestone 4: Google Classroom Sync (example usage)
# This module demonstrates how to list courses using an API key (simple) or OAuth.
def list_courses_simulated():
    return [
        {'id':'c1','name':'Math 101'},
        {'id':'c2','name':'Science 201'}
    ]
if __name__ == '__main__':
    for c in list_courses_simulated():
        print(c['id'], c['name'])
