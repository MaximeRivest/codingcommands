# Goal

This repository is the my place to search for tools that can assist and accelerate my programming while leaving me in the flow, while I can understanding what I am building, while it does not reach outrageous cost, etc.

I believe ai programs can help us do that more effectively then ai coding assistants.

For instance we could have these command:

```python
def boilerplate_generator(library_framework_name):
    """
    Given a library or framework name, the general boiler plate for it is returned.

    This boiler plate is produced with slight adaptation to the current users project.

    This is grounded in test, readme, examples, docs from the framework (that context is automatically (programatically gathered))
    """
```



```python
def fill_in_function(line_position, file_path_of_function):
    """
    Given a line position in a file, the focused function is detected and gathered and

    all the context is provided so that the internal implementation of that function is automatically 

    generated.
    """
```


```python
def test_that():
    """
    produce a test for what is currently in focus
    """
```

```python
def where_to():
    """
    Given context and code, decid where that code belong, maybe provide options
    """
```

```python
def docstring():
    """
    Write the docstring
    """
```

```python
def update_docs():
    """
    update the docs based on changes
    """
```

`surprise reports`

for commit for pr for doc for plan for algorithms, for data model, etc.

 
```python
def make_usage_example():
```


```python
def explain_bug():
```


```python
def port_to():
    """
    recode something, form numpy to jax, jax to pytorch, dataclass to pydantic, etc
    """
```

```python
def explain_all_line():
```


# Interface

As I iterate, I will need to have easy access to the prompt, inputs and outputs for these programs, a good easy to navigate from keyboard way to pick these programs, receiving the response in my clipboard and easily open a side by side view write the write side is editable and saveable (can become training set). 

Needs an easy way to define more of these, will need powerful programatic (graph based) context harvester and change maker.

first, I need a database and a server. should be a parquet. this will be a deamon app. with a vscode extension hooking into it.

each program checkpoint will be stored and associated to a system the system will have a unmutable signature.

each root projects will have a .codingcommands for codingscommands related things.

