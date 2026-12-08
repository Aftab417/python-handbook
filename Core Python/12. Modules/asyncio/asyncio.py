##################------------------  Asynchronous programming  ----------------------################

# Asynchronous programming is a way of writing code that doesn’t block execution while waiting for slow operations (like file I/O, API calls, or database queries).
# Instead of stopping everything until one task finishes, Python can switch to another task while waiting.

# It’s like:
# You put water to boil → while it’s heating, you chop vegetables → when it’s ready, you come back.
# That’s asynchronous (non-blocking).

# In contrast, synchronous (blocking) programming would be:
# You boil water → stand doing nothing for 10 minutes → then start chopping.


# With asynchronous programming, the server can process thousands of requests concurrently,
#  because it switches between tasks when one is waiting for I/O.



##################------------------  The Event Loop  ------------------######################

# The Event Loop — the Heart of Async in Python
# At the core of async programming is the event loop.
# It’s like a scheduler that keeps track of multiple tasks and decides:
# Which task to run next
# Which task is waiting
# When a task is finished

# You can think of it like this:
# ┌──────────────────────┐
# │  Event Loop          │
# ├──────────────────────┤
# │ Task 1: Waiting for DB│
# │ Task 2: Fetching API  │
# │ Task 3: Writing file  │
# │ Task 4: Ready to run  │
# └──────────────────────┘

# The event loop quickly switches between tasks — this is called cooperative multitasking.