# ==================================
# Topic 1: File handling
# ==================================
# 1. What is the difference between r, w, and a modes?
# Ansewer:r is used to read the file w is used to write and a is used to append

# 2. What happens if you open a nonexistent file using r mode?
#  Ansewer: it gives FileNotFound error

# 3. What is the advantage of with open()?
# Ansewer:it automatically closes the file

# 4. What is the difference between read(), readline() and readlines()?
# Ansewer:read reads the all files content readline reads only a single line and readlines reads multiple lines

# 5. What is the purpose of pathlib?
# Ansewer: pathlib helps create, locate, navigate and manage file and folder paths.


# ==================================
# Topic 2: Exception Handling
# ==================================

# Q1. What is the purpose of try and except?
# Answer: try contains code that may cause an error. except handles the error.


# Q2. What is the purpose of else in exception handling?
# Answer: else executes when no exception occurs in the try block.


# Q3. When does finally execute?
# Answer:Every time it executes finally executes whether an exception occurs or not.


# Q4. What is the difference between Exception and FileNotFoundError?
# Answer: Exception is a general base exception class. FileNotFoundError is a specific built-in exception.


# Q5. What happens if an exception is not handled?
# Answer: An unhandled exception produces an error traceback and may stop the program.

# ==================================
# Topic 3: Modules and Packages
# ==================================

# Q1. What is a module in Python?
# Answer: A module is a (.py) file that contains reusable code such as functions and variables


# Q2. What is a package in Python?
# Answer: A package is a collection of related Python modules organized in a folder.


# Q3. What is the purpose of the import statement?
# Answer: The import statement allows us to use code from another module.


# Q4. What is the difference between import and from-import?
# Answer: import imports the module, while from-import imports a specific item from it.


# Q5. Name two built-in Python modules.
# Answer: math and random


# ==================================
# Topic 4: Advanced Functions
# ==================================

# Q1. What are function parameters?
# Answer: function parameters are varibales listed inside functions parentheses they recieve values when the function is called

# Q2. What is the purpose of the return statement?
# Answer: The return statement sends a result back from a function

# Q3. What is variable scope?
# Answer: Scope means where a variable can be accessed in a program.- Local variable: Created inside a function; normally accessible only inside it.
#        - Global variable: Created outside a function; accessible throughout the module.

# Q4. What is *args in Python?
# Answer: *args allows a function to accept multiple positional arguments.

# Q5. What is **kwargs in Python?
# Answer: **kwargs allows a function to accept multiple keyword arguments.


# ==================================
# Topic 5: Lambda and Sorting
# ==================================

# Q1. What is a lambda function?
# Answer:A lambda function is a small anonymous function (a function without a name) written in a single expression.


# Q2. What is the difference between a normal function and a lambda function?
# Answer: Normal function uses def and lambda uses lambda


# Q3. What is the purpose of the key parameter in sorting?
# Answer:The key parameter tells Python which value to use when sorting items.


# Q4. How can we use lambda with sorted()?
# Answer:We can use lambda with sorted() to customize sorting.


# ==================================
# Topic 6: map() and filter()
# ==================================

# Q1. What is the purpose of map()?
# Answer: map() applies the lambda function to every number.


# Q2. What is the purpose of filter()?
# Answer: The filter() function selects items from an iterable based on a condition.


# Q3. What is the difference between map() and filter()?
# Answer: map() Applies a function to every item filter() Keeps items that satisfy a condition


# Q4. What does map() return in Python 3?
# Answer: In Python 3, map() returns a map object (iterator).


# Q5. What does filter() return in Python 3?
# Answer: In Python 3, filter() returns a filter object (iterator).



# ==================================
# Topic 7: Comprehensions
# ==================================

# Q1. What is list comprehension?
# Answer: List comprehension is a short way to create a new list using an iterable.


# Q2. What is dictionary comprehension?
# Answer: Dictionary comprehension is a short way to create a dictionary using a key-value pair expression.


# Q3. What is set comprehension?
# Answer: Set comprehension is a short way to create a set.


# Q4. What is the main advantage of comprehensions?
# Answer: - Shorter and cleaner code. Creates lists, dictionaries and sets conveniently. Often easier to read than writing a loop for simple transformations.


# Q5. Write the basic syntax of list comprehension.
# Answer: List [expression for item in iterable] Dictionary {key: value for item in iterable}  set {expression for item in iterable}


# ==================================
# Topic 8: Revision Mini-Project
# ==================================

# Q1. Why do we use functions in a project?
# Answer: Functions divide a program into smaller reusable
#         blocks of code and make it easier to manage.

# Q2. How can list comprehension help process student marks?
# Answer: It can create a new list by processing or filtering
#         student marks in a short and clean way.

# Q3. Which file mode is used to append data to a file?
# Answer: "a" mode.

# Q4. Why is file handling useful in a project?
# Answer: File handling allows us to save, read, update and
#         manage data in files.

# Q5. How do functions, comprehensions and file handling
# work together in a Python project?
# Answer: Functions organize the program, comprehensions
#         process data, and file handling stores data.


# ==================================
# Topic 9: Git and GitHub
# ==================================

# Q1. What is Git?
# Answer: Git is a version control system used to track
#         changes in code.

# Q2. What is version control?
# Answer: Version control helps track and manage changes
#         made to files over time.

# Q3. What is a repository?
# Answer: A repository is a place where project files
#         and their version history are stored.

# Q4. What is a commit?
# Answer: A commit is a saved snapshot of changes
#         in a Git repository.

# Q5. What is a branch?
# Answer: A branch is a separate line of development
#         that allows us to work without changing
#         the main branch directly.


# Q6. What is GitHub?
# Answer: GitHub is an online platform used to host
#         and manage Git repositories.

# Q7. What is the difference between Git and GitHub?
# Answer: Git is a version control system, while GitHub
#         is an online platform for hosting Git repositories.

# Q8. What is git push?
# Answer: It uploads local commits to a remote repository.

# Q9. What is git pull?
# Answer: It downloads and integrates changes from
#         a remote repository.

# Q10. What is git clone?
# Answer: It creates a local copy of a remote repository.

# Q11. What is a README file?
# Answer: README explains the project, its purpose,
#         features and instructions.

# Q12. What is .gitignore?
# Answer: .gitignore tells Git which files and folders
#         should not be tracked.

# Q13. What is requirements.txt?
# Answer: It contains the Python packages required
#         to run a project.


# ==================================
# Topic 10: MySQL and Python
# ==================================

# Q1. What is a database?
# Answer: A database is an organized collection of data.

# Q2. What is MySQL?
# Answer: MySQL is a relational database management system.

# Q3. What is mysql.connector?
# Answer: mysql.connector is a Python library used
#         to connect Python applications with MySQL.

# Q4. What is a database connection?
# Answer: A database connection allows a Python program
#         to communicate with a database.

# Q5. What is a cursor?
# Answer: A cursor is an object used to execute SQL
#         queries and retrieve results.

# Q6. What does CRUD stand for?
# Answer: Create, Read, Update and Delete.

# Q7. Which SQL command is used to insert data?
# Answer: INSERT.

# Q8. Which SQL command is used to retrieve data?
# Answer: SELECT.

# Q9. Which SQL command is used to modify existing data?
# Answer: UPDATE.

# Q10. Which SQL command is used to delete data?
# Answer: DELETE.

# Q11. What are parameterized queries?
# Answer: Parameterized queries use placeholders to pass
#         values separately from SQL statements.
#         They help prevent SQL injection.

# Q12. Why should we close a database connection?
# Answer: To release database resources after completing
#         database operations.


# ==================================
# Topic 11: HTTP, APIs and Requests
# ==================================

# Q1. What is an API?
# Answer: API stands for Application Programming Interface.
#         It allows different software applications
#         to communicate with each other.

# Q2. What is HTTP?
# Answer: HTTP stands for Hypertext Transfer Protocol.
#         It is used for communication between clients
#         and servers.

# Q3. What is an HTTP request?
# Answer: An HTTP request is a message sent by a client
#         to a server to request an action or resource.

# Q4. What is an HTTP response?
# Answer: An HTTP response is the message sent back
#         by the server to the client.

# Q5. What are HTTP status codes?
# Answer: Status codes indicate the result of an
#         HTTP request.

# Q6. What does status code 200 mean?
# Answer: The request was successful.

# Q7. What does status code 404 mean?
# Answer: The requested resource was not found.

# Q8. What does status code 500 mean?
# Answer: An internal server error occurred.

# Q9. What is the requests library?
# Answer: requests is a Python library used to send
#         HTTP requests.

# Q10. What is GET?
# Answer: GET is an HTTP method used to retrieve data
#         from a server.

# Q11. What is POST?
# Answer: POST is an HTTP method commonly used to
#         send data to a server.

# Q12. What is JSON?
# Answer: JSON stands for JavaScript Object Notation.
#         It is a lightweight data format used to
#         exchange information.

# Q13. What does response.json() do?
# Answer: It converts a JSON response into Python data.

# Q14. What are query parameters?
# Answer: Query parameters are additional values sent
#         in a URL to filter or customize a request.

# Q15. What is API authentication?
# Answer: Authentication verifies the identity or
#         permissions of a user or application.

# Q16. What is raise_for_status()?
# Answer: It raises an HTTPError if the response
#         contains an unsuccessful HTTP status code.


# ==================================
# Topic 12: Public API Explorer
# ==================================

# Q1. What is the purpose of the Public API Explorer?
# Answer: It is a Python project that retrieves and
#         displays data from a public API.

# Q2. Which API was used in this project?
# Answer: JSONPlaceholder API.

# Q3. What is the purpose of get_all_posts()?
# Answer: It retrieves all posts from the API.

# Q4. What is the purpose of get_post_by_id()?
# Answer: It retrieves a particular post using its ID.

# Q5. What is the purpose of search_posts()?
# Answer: It searches posts based on a title keyword.

# Q6. Why do we use functions in the project?
# Answer: Functions organize code and make it reusable.

# Q7. Why do we use exception handling?
# Answer: It handles errors and prevents unexpected
#         program crashes.

# Q8. Why do we validate user input?
# Answer: To ensure users enter acceptable values
#         before processing their requests.

# Q9. Why do we separate API handling and menu code?
# Answer: It keeps the project organized and makes
#         the code easier to maintain.

