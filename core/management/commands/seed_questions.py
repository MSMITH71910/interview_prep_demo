from django.core.management.base import BaseCommand
from core.models import Category, Question


QUESTION_BANK = {
    'Python Fundamentals': {
        'track': 'python',
        'icon': 'fa-snake',
        'order': 1,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What is the output of: print(type([]))?',
                'option_a': "<class 'array'>", 'option_b': "<class 'list'>",
                'option_c': "<class 'tuple'>", 'option_d': "<class 'set'>",
                'correct_option': 'b',
                'explanation': 'The [] literal creates a list object. type([]) returns <class \'list\'>.',
            },
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'Which of the following is an immutable data type in Python?',
                'option_a': 'List', 'option_b': 'Dictionary',
                'option_c': 'Tuple', 'option_d': 'Set',
                'correct_option': 'c',
                'explanation': 'Tuples are immutable — once created they cannot be modified. Lists, dicts, and sets are mutable.',
            },
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What keyword is used to define a function in Python?',
                'option_a': 'function', 'option_b': 'def',
                'option_c': 'fun', 'option_d': 'lambda',
                'correct_option': 'b',
                'explanation': '`def` is used to define a named function. `lambda` creates anonymous single-expression functions.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What is the result of: bool("") and bool("0")?',
                'option_a': 'True, True', 'option_b': 'False, False',
                'option_c': 'False, True', 'option_d': 'True, False',
                'correct_option': 'c',
                'explanation': 'An empty string is falsy. Any non-empty string (even "0") is truthy.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'Which method removes AND returns the last element of a list?',
                'option_a': 'remove()', 'option_b': 'del',
                'option_c': 'pop()', 'option_d': 'discard()',
                'correct_option': 'c',
                'explanation': 'list.pop() removes and returns the last item (or item at a specified index). remove() deletes by value without returning.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What does the `*args` parameter allow in a function definition?',
                'option_a': 'Only keyword arguments', 'option_b': 'A variable number of positional arguments',
                'option_c': 'A fixed number of arguments', 'option_d': 'Only one argument',
                'correct_option': 'b',
                'explanation': '*args collects extra positional arguments into a tuple, enabling functions to accept variable-length argument lists.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'Explain the difference between shallow copy and deep copy in Python.',
                'model_answer': 'A shallow copy (copy.copy()) creates a new object but inserts references to the objects in the original. A deep copy (copy.deepcopy()) creates a new object and recursively copies all objects found in the original, so modifying a nested object in the deep copy does not affect the original.',
                'explanation': 'Use deepcopy when you need fully independent nested structures. Shallow copy is sufficient for flat structures.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'What are Python decorators? Give a practical example of when you would use one.',
                'model_answer': 'A decorator is a function that takes another function and extends its behavior without modifying it. Common uses: @login_required to guard views, @staticmethod/@classmethod to change method type, @property to expose class attributes, timing/logging wrappers, and caching with @functools.lru_cache.',
                'explanation': 'Decorators follow the Open/Closed principle — extending behavior without changing source code.',
            },
            {
                'type': 'written', 'difficulty': 'hard',
                'text': 'Explain Python\'s Global Interpreter Lock (GIL). How does it affect multithreading vs multiprocessing?',
                'model_answer': 'The GIL is a mutex that prevents multiple native threads from executing Python bytecode simultaneously in CPython. This means threads cannot truly run in parallel for CPU-bound tasks. For I/O-bound tasks, the GIL is released during blocking I/O so threading still helps. For CPU-bound parallelism, use multiprocessing (separate processes, each with their own GIL) or libraries like NumPy that release the GIL internally.',
                'explanation': 'Understanding the GIL is critical for Python concurrency decisions.',
            },
            {
                'type': 'mcq', 'difficulty': 'hard',
                'text': 'What is the output of: x = [1,2,3]; y = x; y.append(4); print(x)?',
                'option_a': '[1, 2, 3]', 'option_b': '[1, 2, 3, 4]',
                'option_c': 'Error', 'option_d': 'None',
                'correct_option': 'b',
                'explanation': 'y = x does NOT create a copy — both variables point to the same list object. Mutating y also mutates x.',
            },
        ],
    },
    'Object-Oriented Python': {
        'track': 'python',
        'icon': 'fa-cube',
        'order': 2,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'Which method is called when an instance of a class is created?',
                'option_a': '__create__', 'option_b': '__new__',
                'option_c': '__init__', 'option_d': '__start__',
                'correct_option': 'c',
                'explanation': '__init__ is the initializer called after the object is created. __new__ is what actually creates the instance (less commonly overridden).',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What does `super()` do in Python?',
                'option_a': 'Creates a new parent class', 'option_b': 'Calls the parent class method',
                'option_c': 'Deletes the child class', 'option_d': 'Makes a class abstract',
                'correct_option': 'b',
                'explanation': 'super() returns a proxy that delegates method calls to the parent class, enabling cooperative multiple inheritance.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'Explain the four pillars of Object-Oriented Programming with Python examples.',
                'model_answer': '1. Encapsulation: bundling data and methods (class Person with private _name). 2. Abstraction: hiding implementation details (ABC, abstract methods). 3. Inheritance: child class inherits from parent (class Dog(Animal)). 4. Polymorphism: same interface, different behavior (overriding __str__, method overriding).',
                'explanation': 'These four concepts form the basis of OOP design questions in interviews.',
            },
            {
                'type': 'mcq', 'difficulty': 'hard',
                'text': 'What is the Method Resolution Order (MRO) in Python?',
                'option_a': 'The order in which Python searches for a method in a class hierarchy',
                'option_b': 'The order methods are defined in a class',
                'option_c': 'The number of arguments a method takes',
                'option_d': 'The return type of a method',
                'correct_option': 'a',
                'explanation': 'MRO (C3 linearization) determines which parent class method is called in multiple inheritance. Use ClassName.__mro__ to inspect it.',
            },
        ],
    },
    'Python Data Structures': {
        'track': 'python',
        'icon': 'fa-database',
        'order': 3,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What is the average time complexity of a dictionary lookup in Python?',
                'option_a': 'O(n)', 'option_b': 'O(log n)',
                'option_c': 'O(1)', 'option_d': 'O(n²)',
                'correct_option': 'c',
                'explanation': 'Python dicts are implemented as hash tables. Average-case lookup, insert, and delete are O(1). Worst case (hash collisions) is O(n) but extremely rare.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'Which collection from `collections` module is best for counting frequency of elements?',
                'option_a': 'defaultdict', 'option_b': 'OrderedDict',
                'option_c': 'Counter', 'option_d': 'deque',
                'correct_option': 'c',
                'explanation': 'collections.Counter is a dict subclass specifically designed for counting hashable objects. Counter("hello") → Counter({"l":2,"h":1,"e":1,"o":1}).',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'When would you use a deque over a list in Python? Explain with time complexity.',
                'model_answer': 'Use deque (collections.deque) when you need O(1) append/pop from both ends. list.append() is O(1) amortized but list.insert(0, x) or list.pop(0) are O(n) because all elements must shift. deque.appendleft() and deque.popleft() are O(1). Ideal for queues, BFS, sliding windows.',
                'explanation': 'This is a common algorithm interview question about choosing the right data structure.',
            },
        ],
    },
    'Django Fundamentals': {
        'track': 'django',
        'icon': 'fa-globe',
        'order': 4,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What file is used to define URL patterns in a Django app?',
                'option_a': 'views.py', 'option_b': 'models.py',
                'option_c': 'urls.py', 'option_d': 'routes.py',
                'correct_option': 'c',
                'explanation': 'urls.py contains urlpatterns — a list of path() or re_path() calls that map URLs to view functions or class-based views.',
            },
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'Which Django ORM method returns a single object or raises an exception?',
                'option_a': 'filter()', 'option_b': 'all()',
                'option_c': 'get()', 'option_d': 'first()',
                'correct_option': 'c',
                'explanation': 'Model.objects.get() returns exactly one object. It raises DoesNotExist if none found, MultipleObjectsReturned if more than one match.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What command creates the database tables from Django models?',
                'option_a': 'python manage.py makemigrations', 'option_b': 'python manage.py migrate',
                'option_c': 'python manage.py syncdb', 'option_d': 'python manage.py createtables',
                'correct_option': 'b',
                'explanation': 'makemigrations creates migration files from model changes. migrate actually applies those migrations to the database.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'Explain the Django MTV (Model-Template-View) architecture.',
                'model_answer': 'Model: defines data structure and business logic, maps to database tables. Template: HTML files with Django template language — handles presentation. View: Python functions/classes that receive HTTP requests, query models, and return responses using templates. Django\'s View is conceptually the Controller in MVC. The framework\'s URL dispatcher routes requests to views.',
                'explanation': 'Understanding the request/response cycle is fundamental for Django interviews.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What does Django\'s `select_related()` do?',
                'option_a': 'Filters a queryset', 'option_b': 'Performs a SQL JOIN to fetch related objects in one query',
                'option_c': 'Deletes related objects', 'option_d': 'Caches query results',
                'correct_option': 'b',
                'explanation': 'select_related() uses SQL JOIN for ForeignKey/OneToOne relationships — reduces N+1 queries. prefetch_related() handles ManyToMany with separate queries.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'What is the N+1 query problem in Django and how do you fix it?',
                'model_answer': 'N+1 occurs when you query a list (1 query) then loop over it accessing a related field (N more queries). Example: for post in Post.objects.all(): print(post.author.name) — fires 1 + N queries. Fix: use select_related() for FK/OneToOne (JOIN) or prefetch_related() for ManyToMany (separate optimized query). Use django-debug-toolbar to detect N+1 issues.',
                'explanation': 'This is one of the most common Django performance issues in interviews.',
            },
            {
                'type': 'mcq', 'difficulty': 'hard',
                'text': 'Which of the following is the correct way to create a custom Django middleware?',
                'option_a': 'A class with __call__ method accepting request and calling get_response',
                'option_b': 'A function decorated with @middleware',
                'option_c': 'A class inheriting from BaseMiddleware',
                'option_d': 'A function added to MIDDLEWARE_CLASSES',
                'correct_option': 'a',
                'explanation': 'Modern Django middleware is a callable that takes get_response in __init__ and implements __call__(request). It can also define process_view, process_exception, process_template_response hooks.',
            },
            {
                'type': 'written', 'difficulty': 'hard',
                'text': 'Explain Django REST Framework serializers and when you would use ModelSerializer vs Serializer.',
                'model_answer': 'Serializers convert complex objects (querysets, model instances) to Python native types for JSON rendering, and validate incoming data. ModelSerializer auto-generates fields from a Model (like ModelForm) — use it for standard CRUD endpoints. Serializer gives full control — use it for non-model data, complex validation, computed fields, or when the API shape differs significantly from the model. Key methods: is_valid(), save(), validated_data, errors.',
                'explanation': 'DRF serializers are a core Django REST Framework interview topic.',
            },
        ],
    },
    'Django Authentication & Security': {
        'track': 'django',
        'icon': 'fa-shield-halved',
        'order': 5,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'Which decorator restricts a Django view to authenticated users only?',
                'option_a': '@auth_required', 'option_b': '@login_required',
                'option_c': '@authenticated', 'option_d': '@user_passes_test',
                'correct_option': 'b',
                'explanation': '@login_required redirects unauthenticated users to settings.LOGIN_URL. For CBVs use LoginRequiredMixin.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'How does Django protect against CSRF attacks?',
                'model_answer': 'Django uses the Synchronizer Token Pattern. The server sends a unique per-session CSRF token in a cookie and expects the same token in POST form data ({% csrf_token %}). The CsrfViewMiddleware validates this on unsafe methods (POST/PUT/DELETE). This prevents cross-site request forgery because attacker sites cannot read the cookie from another origin due to SOP.',
                'explanation': 'CSRF protection is a common security interview question for web developers.',
            },
            {
                'type': 'written', 'difficulty': 'hard',
                'text': 'Explain SQL injection and how Django\'s ORM prevents it.',
                'model_answer': 'SQL injection is when malicious SQL is inserted into a query via user input. Django\'s ORM uses parameterized queries — values are passed as parameters separate from the SQL, so they are never interpreted as SQL code. Example: User.objects.filter(username=user_input) is safe. Using raw() with string formatting is dangerous. Always use params argument with raw() if needed.',
                'explanation': 'SQL injection prevention is one of the most important security concepts for web developers.',
            },
        ],
    },
    'Algorithms & Data Structures': {
        'track': 'algorithms',
        'icon': 'fa-chart-simple',
        'order': 6,
        'questions': [
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What is the time complexity of binary search?',
                'option_a': 'O(n)', 'option_b': 'O(n²)',
                'option_c': 'O(log n)', 'option_d': 'O(1)',
                'correct_option': 'c',
                'explanation': 'Binary search halves the search space each iteration, giving O(log n). The array must be sorted.',
            },
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'Which sorting algorithm has worst-case O(n log n) time complexity?',
                'option_a': 'Bubble Sort', 'option_b': 'Insertion Sort',
                'option_c': 'Quick Sort', 'option_d': 'Merge Sort',
                'correct_option': 'd',
                'explanation': 'Merge Sort always runs in O(n log n) worst/average/best case. Quick Sort is O(n log n) average but O(n²) worst case. Bubble/Insertion are O(n²).',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'Explain Big O notation. What is the difference between O(n) and O(n²)?',
                'model_answer': 'Big O describes the upper bound of an algorithm\'s growth rate relative to input size n, ignoring constants. O(n) = linear — time grows proportionally with input (one loop). O(n²) = quadratic — time grows with the square of input (nested loops). Example: O(n) is printing each element; O(n²) is comparing every pair. For n=1000: O(n) takes 1000 operations, O(n²) takes 1,000,000.',
                'explanation': 'Big O notation is tested in virtually every technical interview.',
            },
            {
                'type': 'mcq', 'difficulty': 'medium',
                'text': 'What data structure uses LIFO (Last In, First Out) ordering?',
                'option_a': 'Queue', 'option_b': 'Stack',
                'option_c': 'Heap', 'option_d': 'Graph',
                'correct_option': 'b',
                'explanation': 'A stack follows LIFO — the last item pushed is the first popped. Python list with append()/pop() implements a stack. Useful for: undo operations, DFS, balanced parentheses.',
            },
            {
                'type': 'written', 'difficulty': 'hard',
                'text': 'Explain the difference between BFS and DFS. When would you choose one over the other?',
                'model_answer': 'BFS (Breadth-First Search) explores level by level using a queue — finds shortest path in unweighted graphs. DFS (Depth-First Search) explores as deep as possible using a stack/recursion — good for topological sort, detecting cycles, maze solving. Use BFS for: shortest path, level-order traversal. Use DFS for: checking connectivity, finding all paths, backtracking problems. BFS uses more memory (entire level in queue); DFS uses less (just the path).',
                'explanation': 'BFS vs DFS is a fundamental graph algorithm question asked at most tech companies.',
            },
        ],
    },
    'Codility Challenges': {
        'track': 'codility',
        'icon': 'fa-terminal',
        'order': 7,
        'questions': [
            {
                'type': 'coding', 'difficulty': 'easy',
                'text': 'FizzBuzz: Write a function that returns "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for multiples of both, and the number as a string otherwise.',
                'starter_code': 'def fizzbuzz(n):\n    # Your code here\n    pass\n\n# Test\nfor i in range(1, 16):\n    print(fizzbuzz(i))',
                'model_answer': 'def fizzbuzz(n):\n    if n % 15 == 0:\n        return "FizzBuzz"\n    elif n % 3 == 0:\n        return "Fizz"\n    elif n % 5 == 0:\n        return "Buzz"\n    else:\n        return str(n)',
                'explanation': 'Key: check 15 (both) BEFORE 3 or 5 individually. Or use: result = ""; if n%3==0: result+="Fizz"; if n%5==0: result+="Buzz"; return result or str(n).',
                'expected_output': '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'easy',
                'text': 'Two Sum: Given an array of integers and a target, return the indices of the two numbers that add up to the target. Assume exactly one solution exists.',
                'starter_code': 'def two_sum(nums, target):\n    # Your code here\n    pass\n\nprint(two_sum([2, 7, 11, 15], 9))  # Expected: [0, 1]\nprint(two_sum([3, 2, 4], 6))       # Expected: [1, 2]',
                'model_answer': 'def two_sum(nums, target):\n    seen = {}\n    for i, num in enumerate(nums):\n        complement = target - num\n        if complement in seen:\n            return [seen[complement], i]\n        seen[num] = i\n    return []',
                'explanation': 'Optimal O(n) solution uses a hash map. For each number, check if target - num was seen before. Naive O(n²) uses nested loops.',
                'expected_output': '[0, 1]\n[1, 2]',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'medium',
                'text': 'Reverse a String Without Built-ins: Write a function to reverse a string using only a loop (no [::-1] or reversed()).',
                'starter_code': 'def reverse_string(s):\n    # Your code here — no slicing [::-1] or reversed()\n    pass\n\nprint(reverse_string("hello"))    # Expected: "olleh"\nprint(reverse_string("Python"))   # Expected: "nohtyP"',
                'model_answer': 'def reverse_string(s):\n    result = []\n    for i in range(len(s) - 1, -1, -1):\n        result.append(s[i])\n    return "".join(result)',
                'explanation': 'Two-pointer approach: swap characters from both ends moving inward. With array: use result.append from right to left then join.',
                'expected_output': 'olleh\nnohtyP',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'medium',
                'text': 'Find the Missing Number: Given a list of n-1 integers in range 1 to n with one missing, find the missing number in O(n) time and O(1) space.',
                'starter_code': 'def find_missing(nums, n):\n    # Your code here\n    # Hint: use sum formula n*(n+1)/2\n    pass\n\nprint(find_missing([1, 2, 4, 5, 6], 6))  # Expected: 3\nprint(find_missing([3, 7, 1, 2, 6, 4], 7)) # Expected: 5',
                'model_answer': 'def find_missing(nums, n):\n    expected_sum = n * (n + 1) // 2\n    actual_sum = sum(nums)\n    return expected_sum - actual_sum',
                'explanation': 'Sum of 1..n = n*(n+1)/2. Subtract actual sum to get missing number. O(n) time, O(1) space. XOR approach also works.',
                'expected_output': '3\n5',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'medium',
                'text': 'Valid Parentheses: Write a function that returns True if the string of parentheses (), [], {} is valid (properly opened and closed).',
                'starter_code': 'def is_valid(s):\n    # Your code here\n    pass\n\nprint(is_valid("()[]{}"))   # True\nprint(is_valid("([)]"))     # False\nprint(is_valid("{[]}"))     # True\nprint(is_valid("("))        # False',
                'model_answer': 'def is_valid(s):\n    stack = []\n    mapping = {")": "(", "}": "{", "]": "["}\n    for char in s:\n        if char in mapping:\n            top = stack.pop() if stack else "#"\n            if mapping[char] != top:\n                return False\n        else:\n            stack.append(char)\n    return len(stack) == 0',
                'explanation': 'Use a stack. Push opening brackets. On closing bracket, pop and check if it matches. Return True only if stack is empty at end.',
                'expected_output': 'True\nFalse\nTrue\nFalse',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'hard',
                'text': 'Maximum Subarray (Kadane\'s Algorithm): Find the contiguous subarray with the largest sum. Return the sum.',
                'starter_code': 'def max_subarray(nums):\n    # Your code here\n    # Implement Kadane\'s algorithm — O(n) time\n    pass\n\nprint(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))  # Expected: 6\nprint(max_subarray([1]))                        # Expected: 1\nprint(max_subarray([-1,-2,-3]))                 # Expected: -1',
                'model_answer': 'def max_subarray(nums):\n    max_sum = current_sum = nums[0]\n    for num in nums[1:]:\n        current_sum = max(num, current_sum + num)\n        max_sum = max(max_sum, current_sum)\n    return max_sum',
                'explanation': 'Kadane\'s: at each position decide whether to extend the current subarray or start fresh. O(n) time, O(1) space. The key insight: if current_sum goes negative, reset to just the current element.',
                'expected_output': '6\n1\n-1',
                'time_limit': 10,
            },
            {
                'type': 'coding', 'difficulty': 'hard',
                'text': 'Binary Search Implementation: Implement binary search that returns the index of target in a sorted array, or -1 if not found.',
                'starter_code': 'def binary_search(nums, target):\n    # Implement iterative binary search\n    pass\n\nprint(binary_search([1,3,5,7,9,11], 7))   # Expected: 3\nprint(binary_search([1,3,5,7,9,11], 6))   # Expected: -1\nprint(binary_search([1], 1))              # Expected: 0',
                'model_answer': 'def binary_search(nums, target):\n    left, right = 0, len(nums) - 1\n    while left <= right:\n        mid = left + (right - left) // 2\n        if nums[mid] == target:\n            return mid\n        elif nums[mid] < target:\n            left = mid + 1\n        else:\n            right = mid - 1\n    return -1',
                'explanation': 'Use left + (right - left) // 2 instead of (left+right)//2 to avoid integer overflow. Adjust left/right based on comparison with target.',
                'expected_output': '3\n-1\n0',
                'time_limit': 10,
            },
        ],
    },
    'General Software Engineering': {
        'track': 'general',
        'icon': 'fa-laptop-code',
        'order': 8,
        'questions': [
            {
                'type': 'written', 'difficulty': 'easy',
                'text': 'What is the difference between Git merge and Git rebase?',
                'model_answer': 'Merge combines two branches creating a new merge commit, preserving the full history. Rebase moves/replays commits from one branch onto another, creating a linear history but rewriting commit hashes. Use merge for shared/public branches (preserves history); use rebase for local/feature branches to clean up history before merging. Never rebase shared branches.',
                'explanation': 'Git workflow questions are common in all software developer interviews.',
            },
            {
                'type': 'mcq', 'difficulty': 'easy',
                'text': 'What does REST stand for?',
                'option_a': 'Remote Execution State Transfer', 'option_b': 'Representational State Transfer',
                'option_c': 'Resource Entity State Transfer', 'option_d': 'Responsive Entity System Transfer',
                'correct_option': 'b',
                'explanation': 'REST (Representational State Transfer) is an architectural style for distributed systems using HTTP methods (GET, POST, PUT, DELETE) and stateless communication.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'Explain SOLID principles with brief examples.',
                'model_answer': 'S - Single Responsibility: a class should have only one reason to change. O - Open/Closed: open for extension, closed for modification (use inheritance/interfaces). L - Liskov Substitution: subclasses should be usable wherever their parent is used. I - Interface Segregation: prefer small specific interfaces over large general ones. D - Dependency Inversion: depend on abstractions not concretions (inject dependencies).',
                'explanation': 'SOLID principles are a staple of senior developer interviews.',
            },
            {
                'type': 'written', 'difficulty': 'medium',
                'text': 'What is the difference between SQL and NoSQL databases? When would you choose each?',
                'model_answer': 'SQL (relational): structured schema, ACID transactions, tables with relations, good for complex queries and data integrity (PostgreSQL, MySQL). NoSQL: flexible schema, horizontal scaling, various models (document/key-value/graph). Use SQL for: financial data, complex relationships, reporting. Use NoSQL for: high-write throughput, unstructured data, real-time apps, document storage (MongoDB, Redis, Cassandra).',
                'explanation': 'Database choice questions are asked at all levels in software developer interviews.',
            },
            {
                'type': 'written', 'difficulty': 'hard',
                'text': 'Explain microservices architecture vs monolithic architecture. What are the trade-offs?',
                'model_answer': 'Monolithic: single deployable unit, simple to develop/test initially, but harder to scale specific components and can become unwieldy. Microservices: independently deployable services communicating via APIs, enables team autonomy, targeted scaling, and polyglot tech. Trade-offs: microservices add distributed system complexity (network latency, service discovery, distributed tracing, data consistency), operational overhead. Start monolithic, extract services when justified by scale/team size.',
                'explanation': 'Architecture design questions test senior-level understanding.',
            },
        ],
    },
}


class Command(BaseCommand):
    help = 'Seed the database with interview questions'

    def handle(self, *args, **options):
        total_cats = 0
        total_qs = 0

        for cat_name, data in QUESTION_BANK.items():
            cat, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={
                    'track': data['track'],
                    'icon': data['icon'],
                    'order': data['order'],
                    'description': f"Practice {cat_name} interview questions",
                }
            )
            if created:
                total_cats += 1

            for i, q in enumerate(data['questions']):
                obj, q_created = Question.objects.get_or_create(
                    category=cat,
                    text=q['text'],
                    defaults={
                        'question_type': q['type'],
                        'difficulty': q['difficulty'],
                        'explanation': q.get('explanation', ''),
                        'model_answer': q.get('model_answer', ''),
                        'starter_code': q.get('starter_code', ''),
                        'expected_output': q.get('expected_output', ''),
                        'option_a': q.get('option_a', ''),
                        'option_b': q.get('option_b', ''),
                        'option_c': q.get('option_c', ''),
                        'option_d': q.get('option_d', ''),
                        'correct_option': q.get('correct_option', ''),
                        'time_limit': q.get('time_limit', 5),
                        'order': i,
                    }
                )
                if q_created:
                    total_qs += 1

        self.stdout.write(self.style.SUCCESS(
            f'Seeded {total_cats} categories and {total_qs} questions.'
        ))
