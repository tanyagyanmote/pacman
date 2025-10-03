"""
In this file, you will implement generic search algorithms which are called by Pacman agents.
"""
from pacai.util.stack import Stack
from pacai.util.queue import Queue
from pacai.util.priorityQueue import PriorityQueue

# got some debugging help from section for my DFS

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first [p 85].

    Your search algorithm needs to return a list of actions that reaches the goal.
    Make sure to implement a graph search algorithm [Fig. 3.7].

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:
    ```
    print("Start: %s" % (str(problem.startingState())))
    print("Is the start a goal?: %s" % (problem.isGoal(problem.startingState())))
    print("Start's successors: %s" % (problem.successorStates(problem.startingState())))
    ```
    """
    # *** Your Code Here ***
    # print("Start: %s" % (str(problem.startingState())))
    # print("Is the start a goal?: %s" % (problem.isGoal(problem.startingState())))
    # print("Start's successors: %s" % (problem.successorStates(problem.startingState())))
    fringe = Stack()
    fringe.push((problem.startingState(), [], []))
    while not fringe.isEmpty():
        # print("Fringe before pop:", fringe.list)
        current_state, actions, visited = fringe.pop()
        # print("Popped from fringe:", (current_state, actions, visited))
        if problem.isGoal(current_state):
            return actions
        if current_state not in visited:
            visited.append(current_state)
            for next_state, action, _ in problem.successorStates(current_state):
                if next_state not in visited:
                    fringe.push((next_state, actions + [action], visited))
    return []

    # raise NotImplementedError()

def breadthFirstSearch(problem):
    """
    Search the shallowest nodes in the search tree first. [p 81]
    """
    # *** Your Code Here ***
    # print("Start: %s" % (str(problem.startingState())))
    # print("Is the start a goal?: %s" % (problem.isGoal(problem.startingState())))
    # print("Start's successors: %s" % (problem.successorStates(problem.startingState())))
    fringe = Queue()
    visited = set()
    fringe.push((problem.startingState(), []))
    while not fringe.isEmpty():
        current_state, actions = fringe.pop()
        if problem.isGoal(current_state):
            # print(f"Total nodes expanded: {problem._expanded}")
            return actions
        if current_state not in visited:
            visited.add(current_state)
            for next_state, action, _ in problem.successorStates(current_state):
                if next_state not in visited:
                    fringe.push((next_state, actions + [action]))
    # print(f"Total nodes expanded: {problem._expanded}")
    return []
    # raise NotImplementedError()

def uniformCostSearch(problem):
    """
    Search the node of least total cost first.
    """

    # *** Your Code Here ***
    # print("Start: %s" % (str(problem.startingState())))
    # print("Is the start a goal?: %s" % (problem.isGoal(problem.startingState())))
    # print("Start's successors: %s" % (problem.successorStates(problem.startingState()))
    fringe = PriorityQueue()
    fringe.push((problem.startingState(), [], 0), 0)
    visited = {}
    while not fringe.isEmpty():
        current_state, actions, current_cost = fringe.pop()
        if problem.isGoal(current_state):
            return actions
        if current_state not in visited or visited[current_state] > current_cost:
            visited[current_state] = current_cost
            for next_state, action, step_cost in problem.successorStates(current_state):
                cost = current_cost + step_cost
                fringe.push((next_state, actions + [action], (cost)), cost)
    return []
    raise NotImplementedError()

def aStarSearch(problem, heuristic):
    """
    Search the node that has the lowest combined cost and heuristic first.
    """
    # *** Your Code Here ***
    # print("Start: %s" % (str(problem.startingState())))
    # print("Is the start a goal?: %s" % (problem.isGoal(problem.startingState())))
    # print("Start's successors: %s" % (problem.successorStates(problem.startingState()))
    fringe = PriorityQueue()
    fringe.push((problem.startingState(), [], 0), 0 + heuristic(problem.startingState(), problem))
    visited = {}
    while not fringe.isEmpty():
        current_state, actions, current_cost = fringe.pop()
        if problem.isGoal(current_state):
            return actions
        if current_state not in visited or visited[current_state] > current_cost:
            visited[current_state] = current_cost
            for next_state, action, step_cost in problem.successorStates(current_state):
                cost = current_cost + step_cost
                total = cost + heuristic(next_state, problem)
                fringe.push((next_state, actions + [action], cost), total)
    return []
