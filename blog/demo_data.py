"""Sample content used by `manage.py seed_demo`.

Each post is (title, category, tags, excerpt, content).
"""

CATEGORIES = {
    'Web Development': 'Building websites and web applications.',
    'Machine Learning': 'Models, data and practical ML.',
    'Databases': 'Storing, querying and designing data.',
    'Career': 'Learning, interviews and growing as a developer.',
}

POSTS = [
    ('Getting Started with Django Views', 'Web Development', ['django', 'python', 'backend'],
     'Function-based and class-based views are the two ways to handle requests in Django.',
     "A Django view takes an HTTP request and returns a response. Function-based views are plain "
     "Python functions, which makes them easy to read when you are starting out. Class-based views "
     "such as ListView, DetailView and CreateView bundle common patterns like pagination, fetching a "
     "single object by slug, and validating forms.\n\nA good rule of thumb: start with a function "
     "when the logic is unusual, and reach for a generic class-based view when you are listing, "
     "showing, creating or editing model objects. Mixins like LoginRequiredMixin add authentication "
     "checks without repeating code in every view."),
    ('Django Forms and Validation Explained', 'Web Development', ['django', 'python', 'forms'],
     'ModelForms turn your models into HTML forms with validation built in.',
     "Django forms handle three jobs: rendering HTML inputs, validating submitted data, and turning "
     "that data into Python objects. A ModelForm generates fields straight from a model, so a Post "
     "model with a title and content becomes a form with the same fields.\n\nCustom validation goes "
     "in clean_<field> methods or in clean for checks that involve several fields. Always use the "
     "csrf_token tag in templates: Django's CSRF middleware rejects form posts without it, which "
     "protects logged-in users from cross-site request forgery."),
    ('Responsive Layouts with Bootstrap Grid', 'Web Development', ['bootstrap', 'css', 'frontend'],
     'How the Bootstrap 12-column grid adapts layouts from phones to desktops.',
     "Bootstrap's grid divides each row into twelve columns. Classes like col-md-4 mean 'take four "
     "of twelve columns on medium screens and up', and stack full width on phones. Combined with the "
     "viewport meta tag, this gives you a responsive layout with no custom CSS.\n\nThe navbar "
     "collapses into a toggle button on small screens, cards line up in rows, and utility classes "
     "handle spacing. For a blog, a main content column of col-md-8 with a col-md-4 sidebar is a "
     "classic responsive layout."),
    ('User Authentication in Django', 'Web Development', ['django', 'security', 'backend'],
     'Login, logout and registration using Django\'s built-in auth system.',
     "Django ships with a complete authentication system: a User model, password hashing with PBKDF2, "
     "session management, and ready-made LoginView and LogoutView. UserCreationForm handles sign-up "
     "with password confirmation, and password validators reject weak or common passwords.\n\n"
     "Protect views with the login_required decorator or LoginRequiredMixin, and restrict editing so "
     "users can only change their own posts by filtering the queryset on request.user. Logout should "
     "be a POST request so that a link on another site cannot log your users out."),
    ('TF-IDF Explained Simply', 'Machine Learning', ['machine-learning', 'nlp', 'python'],
     'Term frequency times inverse document frequency: a classic way to turn text into numbers.',
     "TF-IDF scores how important a word is to one document in a collection. Term frequency counts "
     "how often the word appears in the document. Inverse document frequency lowers the score of "
     "words that appear in many documents, like 'the' or 'python' on a Python blog.\n\nThe result is "
     "a vector for each document, where distinctive words have high weights. Scikit-learn's "
     "TfidfVectorizer builds these vectors in one line, with options for stop words, bigrams and "
     "sublinear term frequency. TF-IDF vectors are the basis of many search engines and "
     "content-based recommendation systems."),
    ('Building a Content-Based Recommendation System', 'Machine Learning',
     ['machine-learning', 'nlp', 'recommendations'],
     'Recommend similar articles using TF-IDF vectors and cosine similarity.',
     "A content-based recommender suggests items similar to the one a user is viewing. For articles, "
     "turn each post's title, tags and text into a TF-IDF vector, then measure cosine similarity "
     "between every pair of vectors. The most similar posts become the recommendations.\n\nCosine "
     "similarity compares the angle between vectors, so a long article and a short one about the "
     "same topic still score as similar. Cache the similarity matrix and rebuild it when posts "
     "change, and fall back to shared tags or categories when there is too little text to compare."),
    ('Cosine Similarity for Text', 'Machine Learning', ['machine-learning', 'nlp', 'math'],
     'Why cosine similarity is the standard way to compare documents.',
     "Cosine similarity measures the angle between two vectors: 1 means they point the same way, 0 "
     "means they share nothing. For text represented as TF-IDF vectors, it tells you how much two "
     "documents use the same distinctive words, regardless of their length.\n\nIt is cheap to "
     "compute with scikit-learn's cosine_similarity, which returns a full matrix for all pairs of "
     "documents. Sorting one row of that matrix gives the nearest neighbours of a document, which is "
     "exactly what a 'related posts' recommendation needs."),
    ('Training Your First Scikit-learn Model', 'Machine Learning', ['machine-learning', 'python'],
     'Fit, predict and evaluate a classifier in a few lines of Python.',
     "Scikit-learn gives every model the same interface: fit on training data, predict on new data. "
     "Split your dataset with train_test_split, fit a LogisticRegression or RandomForestClassifier, "
     "and measure accuracy on the held-out test set.\n\nPipelines chain preprocessing steps, such as "
     "a TfidfVectorizer for text, with a model so the same transformations are applied at training "
     "and prediction time. Cross-validation gives a more reliable estimate of performance than a "
     "single split."),
    ('Why Use PostgreSQL with Django', 'Databases', ['postgresql', 'django', 'sql'],
     'PostgreSQL is the database Django developers reach for in real projects.',
     "Django supports several databases, but PostgreSQL is the most popular choice for production. "
     "It is reliable, handles concurrent writes well, and Django exposes many of its features, such "
     "as full-text search, JSON fields and array fields.\n\nConnecting is a matter of installing "
     "psycopg2, creating a database, and setting the ENGINE, NAME, USER and PASSWORD in DATABASES. "
     "Keep credentials out of source code by loading them from environment variables or a .env file."),
    ('Database Indexes and Query Performance', 'Databases', ['sql', 'postgresql', 'performance'],
     'Indexes make lookups fast; select_related avoids the N+1 query problem.',
     "An index lets the database find rows without scanning the whole table. Unique fields such as a "
     "post slug get an index automatically, which is why looking up a post by slug is fast.\n\nIn "
     "Django, the most common performance problem is N+1 queries: loading a list of posts and then "
     "one extra query per post for its author. select_related joins foreign keys into the first "
     "query and prefetch_related batches many-to-many lookups like tags. Use F expressions to "
     "update counters atomically inside the database."),
    ('Designing Relational Models for a Blog', 'Databases', ['sql', 'django', 'data-modeling'],
     'Foreign keys and many-to-many relations for posts, categories, tags and comments.',
     "A blog maps neatly onto relational tables. Each post has one author and one category, which "
     "are foreign keys. Tags are many-to-many: a post has several tags and a tag belongs to many "
     "posts, so Django creates a join table for you.\n\nComments point to a post with a foreign key, "
     "and a self-referencing parent key allows threaded replies. Choosing on_delete carefully "
     "matters: deleting a post should cascade to its comments, while deleting a category should "
     "just leave posts uncategorised."),
    ('How I Prepare for Developer Interviews', 'Career', ['career', 'interviews', 'learning'],
     'Build projects you can explain end to end, and practise explaining them.',
     "The best interview preparation is a project you understand deeply. Be ready to explain why you "
     "chose each tool, how data flows from a request to the database and back, and what you would "
     "improve with more time.\n\nPractise describing trade-offs honestly: why a TF-IDF recommender "
     "instead of a neural model, why PostgreSQL instead of SQLite, how search stays in sync with your "
     "data. Interviewers value clear reasoning more than buzzwords."),
]

CATEGORIES.update({
    'Python': 'The Python language, its features and its tooling.',
    'DevOps': 'Containers, version control, deployment and automation.',
    'Testing': 'Writing tests that catch bugs before users do.',
})

POSTS += [
    # --- Docker and containers -------------------------------------------------
    ('Docker Containers for Beginners', 'DevOps', ['docker', 'containers', 'devops'],
     'Images, containers and Dockerfiles: package your app with everything it needs.',
     "A Docker container packages an application together with its runtime, libraries and "
     "configuration, so it runs the same on every machine. You describe the container in a "
     "Dockerfile: start from a base image such as python:3.13-slim, copy your code, install "
     "dependencies and set the command to run.\n\n'docker build' turns the Dockerfile into an image, "
     "and 'docker run' starts a container from that image. Containers are lightweight because they "
     "share the host kernel instead of running a full virtual machine. Layer caching makes rebuilds "
     "fast when only your code changes, so copy requirements.txt and install dependencies before "
     "copying the rest of the project."),
    ('Running Django and PostgreSQL with Docker Compose', 'DevOps',
     ['docker', 'containers', 'postgresql', 'django'],
     'One docker-compose.yml file starts your web app and its database together.',
     "Docker Compose runs several containers as one application. A docker-compose.yml for a Django "
     "project usually defines two services: a web container built from your Dockerfile and a db "
     "container using the official postgres image. Compose puts them on a shared network, so Django "
     "connects to the database using the service name 'db' as the host.\n\nStore the PostgreSQL data "
     "in a named volume so it survives when containers are recreated, and pass credentials through "
     "environment variables. 'docker compose up' starts everything, and 'docker compose exec web "
     "python manage.py migrate' runs migrations inside the running web container."),
    ('Kubernetes Explained for Developers', 'DevOps', ['kubernetes', 'containers', 'devops'],
     'Pods, deployments and services: how Kubernetes runs containers at scale.',
     "Kubernetes orchestrates containers across a cluster of machines. You declare the desired state "
     "in YAML, for example 'run three replicas of this container image', and Kubernetes keeps the "
     "cluster in that state, restarting containers that crash and rescheduling them when a node "
     "fails.\n\nThe core objects are pods, which wrap one or more containers; deployments, which "
     "manage rolling updates of pods; and services, which give a stable network address to a set of "
     "pods. For a single small app Docker Compose is enough; Kubernetes pays off when you run many "
     "containers that need scaling, self-healing and zero-downtime deployments."),

    # --- Git ---------------------------------------------------------------------
    ('Git Branching Workflow for Small Teams', 'DevOps', ['git', 'version-control', 'collaboration'],
     'Feature branches, pull requests and a protected main branch.',
     "Git branches let you work on a feature without breaking the main branch. A simple workflow: "
     "create a branch with 'git switch -c feature/search', commit small focused changes, push the "
     "branch and open a pull request. Teammates review the diff, the tests run in CI, and the branch "
     "is merged into main.\n\nKeep branches short-lived so they don't drift far from main. Rebase or "
     "merge main into your branch regularly to pick up other people's commits early, while conflicts "
     "are still small. Protect the main branch so nothing lands without a review."),
    ('Resolving Git Merge Conflicts Calmly', 'DevOps', ['git', 'version-control'],
     'What conflict markers mean and how to fix them step by step.',
     "A merge conflict happens when two branches change the same lines of a file and Git cannot "
     "decide which version to keep. Git marks the conflicting region with <<<<<<<, ======= and "
     ">>>>>>> markers: the top half is your branch, the bottom half is the incoming branch.\n\nEdit "
     "the file to the version you want, delete the markers, then 'git add' the file and continue the "
     "merge or rebase. 'git status' always tells you which files are still conflicted. If things go "
     "wrong, 'git merge --abort' or 'git rebase --abort' returns you to where you started."),
    ('Writing Good Git Commit Messages', 'DevOps', ['git', 'version-control', 'collaboration'],
     'A short summary line, a blank line, and the why behind the change.',
     "A good commit message helps the next person, often future you, understand why the code "
     "changed. Start with a short summary in the imperative mood, like 'Fix slug collision when "
     "titles repeat', under about fifty characters. Leave a blank line, then explain the reason for "
     "the change and anything surprising.\n\nCommit one logical change at a time, so 'git log' and "
     "'git blame' tell a clear story and a bad commit can be reverted on its own. Avoid messages like "
     "'fix stuff' or 'wip' on shared branches."),

    # --- Python language ---------------------------------------------------------
    ('Python List Comprehensions and Generators', 'Python', ['python', 'generators', 'iterators'],
     'Concise loops that build lists, and lazy generators that save memory.',
     "A list comprehension builds a list in one expression: [n * n for n in numbers if n % 2 == 0] "
     "squares the even numbers. It is usually faster and easier to read than an equivalent for loop "
     "with append.\n\nSwap the square brackets for parentheses and you get a generator expression, "
     "which produces values lazily, one at a time, instead of building the whole list in memory. "
     "Generator functions use the yield keyword to do the same thing with more complex logic. Use "
     "generators for large files or streams of data, where holding every item in memory at once "
     "would be wasteful."),
    ('Understanding Python Decorators', 'Python', ['python', 'decorators', 'functions'],
     'Functions that wrap other functions to add behaviour like logging or caching.',
     "In Python, functions are objects: you can pass them as arguments and return them from other "
     "functions. A decorator is a function that takes a function and returns a new function wrapping "
     "it. The @decorator syntax above a def is shorthand for func = decorator(func).\n\nDecorators "
     "add behaviour without changing the wrapped function's code: timing, logging, caching with "
     "functools.lru_cache, or access checks like Django's @login_required. Use functools.wraps inside "
     "your decorator so the wrapped function keeps its name and docstring."),
    ('Python Virtual Environments and pip', 'Python', ['python', 'pip', 'virtualenv'],
     'Give every project its own isolated set of packages.',
     "A virtual environment is a folder containing its own Python interpreter and installed "
     "packages, separate from every other project. Create one with 'python -m venv .venv', activate "
     "it, and pip installs packages into that folder only.\n\nThis prevents version clashes, such as "
     "one project needing Django 4 and another Django 5. Record dependencies in requirements.txt so "
     "anyone can recreate the environment with 'pip install -r requirements.txt'. Never commit the "
     "virtual environment folder itself; add it to .gitignore."),
    ('Type Hints in Modern Python', 'Python', ['python', 'type-hints', 'functions'],
     'Annotate function arguments and return values to catch bugs earlier.',
     "Type hints describe what types a function expects and returns: def total(prices: list[float]) "
     "-> float. Python doesn't enforce them at runtime, but tools like mypy and your editor use them "
     "to catch mistakes before the code runs, such as passing a string where a number is expected.\n\n"
     "Hints also act as documentation that never goes out of date. Start by annotating function "
     "signatures in new code, use Optional or the X | None syntax for values that may be missing, and "
     "let your editor's autocompletion get smarter as a result."),

    # --- Deep learning -----------------------------------------------------------
    ('Neural Networks from Scratch', 'Machine Learning',
     ['deep-learning', 'neural-networks', 'machine-learning'],
     'Neurons, layers, activation functions and backpropagation explained.',
     "A neural network is a stack of layers of neurons. Each neuron computes a weighted sum of its "
     "inputs, adds a bias and passes the result through an activation function such as ReLU. Stacking "
     "layers lets the network learn complex, non-linear patterns.\n\nTraining adjusts the weights to "
     "reduce a loss function. Backpropagation computes the gradient of the loss with respect to every "
     "weight, and gradient descent nudges each weight in the direction that lowers the loss. Repeat "
     "this over many batches and epochs and the network learns to map inputs to the right outputs."),
    ('Convolutional Neural Networks for Images', 'Machine Learning',
     ['deep-learning', 'neural-networks', 'computer-vision'],
     'How convolution layers learn edges, textures and objects from pixels.',
     "Convolutional neural networks, or CNNs, are designed for images. A convolution layer slides "
     "small learned filters across the image, detecting local patterns such as edges. Deeper layers "
     "combine these into textures, shapes and eventually whole objects. Pooling layers shrink the "
     "feature maps so the network focuses on what is present rather than exactly where.\n\nCNNs power "
     "image classification, object detection and medical imaging. Transfer learning lets you start "
     "from a network pretrained on millions of images and fine-tune it on a small dataset of your own."),
    ('Overfitting, Dropout and Regularization', 'Machine Learning',
     ['deep-learning', 'neural-networks', 'machine-learning'],
     'Why a model that aces training data can fail on new data, and how to fix it.',
     "A model overfits when it memorises the training data instead of learning general patterns: "
     "training accuracy keeps rising while validation accuracy stalls or drops. Large neural networks "
     "trained on small datasets overfit easily.\n\nRegularization fights this. Dropout randomly "
     "switches off neurons during training so the network can't rely on any single one. Weight decay "
     "penalises large weights. Early stopping halts training when the validation loss stops "
     "improving, and data augmentation creates more varied training examples from the ones you have."),

    # --- NLP ---------------------------------------------------------------------
    ('Text Preprocessing for NLP', 'Machine Learning', ['nlp', 'text-processing', 'python'],
     'Tokenization, lowercasing, stop words and stemming before you vectorize text.',
     "Raw text is messy, so most NLP pipelines clean it first. Tokenization splits text into words "
     "or sub-words. Lowercasing makes 'Django' and 'django' the same token. Removing punctuation and "
     "stop words, very common words like 'the' and 'is', keeps the focus on meaningful terms.\n\n"
     "Stemming and lemmatization reduce words to a base form, so 'running' and 'runs' both become "
     "'run'. After preprocessing, text is turned into numbers with techniques such as bag of words, "
     "TF-IDF vectors or embeddings, ready for search, classification or similarity."),
    ('Word Embeddings vs TF-IDF', 'Machine Learning', ['nlp', 'embeddings', 'machine-learning'],
     'Sparse keyword vectors versus dense vectors that capture meaning.',
     "TF-IDF represents a document as a sparse vector with one dimension per word in the vocabulary. "
     "It is fast, needs no training data and explains itself, but it only matches exact words: "
     "'car' and 'automobile' look unrelated.\n\nWord embeddings such as word2vec, and sentence "
     "embeddings from transformer models, map text to dense vectors where similar meanings are close "
     "together. Cosine similarity works with both. For a small blog, TF-IDF with cosine similarity is "
     "a strong, cheap baseline; embeddings help when synonyms and paraphrases matter."),

    # --- SQL ---------------------------------------------------------------------
    ('SQL Joins Explained with Examples', 'Databases', ['sql', 'joins', 'postgresql'],
     'INNER, LEFT and RIGHT joins, and when to use each.',
     "A join combines rows from two tables using a related column. An INNER JOIN between posts and "
     "authors returns only posts that have a matching author. A LEFT JOIN returns every post, with "
     "NULLs in the author columns when no match exists, which is useful for finding posts without "
     "a category.\n\nJoins are how relational databases avoid duplicating data: author details live "
     "in one table and posts refer to them by id. In Django, select_related performs a SQL join behind "
     "the scenes, and you can see the generated SQL with str(queryset.query)."),
    ('Database Transactions and ACID', 'Databases', ['sql', 'transactions', 'postgresql'],
     'All-or-nothing changes that keep your data consistent.',
     "A transaction groups several database changes so they either all succeed or all fail. "
     "Transferring money must debit one account and credit another; if the second step fails, the "
     "first must be rolled back. ACID stands for atomicity, consistency, isolation and durability, "
     "the guarantees PostgreSQL gives every transaction.\n\nIn Django, wrap related writes in "
     "transaction.atomic(). If an exception is raised inside the block, every change in it is rolled "
     "back. Isolation also prevents two concurrent requests from seeing each other's half-finished "
     "changes."),

    # --- REST APIs -----------------------------------------------------------------
    ('Designing a Clean REST API', 'Web Development', ['rest-api', 'http', 'backend'],
     'Resources, HTTP methods, status codes and consistent JSON responses.',
     "A REST API exposes resources at URLs and uses HTTP methods to act on them: GET /api/posts/ "
     "lists posts, POST creates one, GET /api/posts/42/ fetches one, PUT or PATCH updates it and "
     "DELETE removes it. Use plural nouns for resources and let the method express the action.\n\n"
     "Return meaningful status codes: 200 for success, 201 when something is created, 400 for "
     "invalid input, 401 when authentication is missing, 404 when a resource doesn't exist. Keep JSON "
     "responses consistent, paginate long lists, and version the API so clients don't break."),
    ('Building APIs with Django REST Framework', 'Web Development',
     ['rest-api', 'django', 'backend'],
     'Serializers, viewsets and routers turn your models into a JSON API.',
     "Django REST Framework, or DRF, is the standard way to build a REST API on top of Django. A "
     "serializer converts model instances to JSON and validates incoming JSON, much like a ModelForm "
     "does for HTML forms. A ModelViewSet provides list, create, retrieve, update and delete "
     "endpoints in a few lines, and a router generates the URLs.\n\nDRF also handles authentication, "
     "permissions, pagination and filtering, and its browsable API lets you explore endpoints in a "
     "web browser while you develop."),
    ('Token Authentication with JWT', 'Web Development', ['rest-api', 'security', 'authentication'],
     'How JSON Web Tokens let APIs authenticate requests without sessions.',
     "Web pages usually authenticate with session cookies, but APIs used by mobile apps or "
     "single-page apps often use tokens instead. A JSON Web Token, or JWT, is a signed string "
     "containing claims such as the user id and an expiry time. The client sends it in the "
     "Authorization header on every request, and the server verifies the signature.\n\nKeep access "
     "tokens short-lived and use refresh tokens to get new ones. Never put secrets in the token "
     "payload, since it is only encoded, not encrypted, and always send tokens over HTTPS."),

    # --- Testing -----------------------------------------------------------------
    ('Unit Testing Django Applications', 'Testing', ['testing', 'django', 'python'],
     'Use Django\'s TestCase and test client to check views, forms and models.',
     "Django's test framework creates a fresh test database for every run and wraps each test in a "
     "transaction that is rolled back afterwards, so tests never affect each other. The test client "
     "sends fake requests to your views: self.client.get('/') returns the response, and assertions "
     "like assertContains check the HTML.\n\nTest behaviour rather than implementation: a logged-out "
     "user is redirected to login, a user can't edit someone else's post, a draft doesn't appear on "
     "the home page. Run the suite with 'python manage.py test' before every commit."),
    ('Pytest Fixtures and Parametrize', 'Testing', ['testing', 'pytest', 'python'],
     'Reusable test setup and running one test against many inputs.',
     "Pytest makes tests plain functions with plain assert statements. Fixtures provide reusable "
     "setup: a function decorated with @pytest.fixture can create a user or a database connection, "
     "and any test that names it as an argument receives it automatically.\n\n@pytest.mark.parametrize "
     "runs the same test against a table of inputs and expected outputs, so one function checks a "
     "dozen edge cases. With the pytest-django plugin you can use pytest for Django projects too, "
     "with fixtures such as client and db built in."),
    ('Test-Driven Development in Practice', 'Testing', ['testing', 'tdd', 'python'],
     'Red, green, refactor: write the failing test first.',
     "Test-driven development flips the usual order: write a test for the behaviour you want, watch "
     "it fail, write the simplest code that makes it pass, then refactor with the test as a safety "
     "net. This red, green, refactor loop keeps changes small and gives you a test suite as a side "
     "effect.\n\nTDD works especially well for bug fixes: first write a test that reproduces the bug, "
     "so you know it is fixed and that it will never quietly come back."),

    # --- Frontend ----------------------------------------------------------------
    ('JavaScript Fetch and Async/Await', 'Web Development', ['javascript', 'frontend', 'rest-api'],
     'Call APIs from the browser without callbacks piling up.',
     "The fetch function requests a URL from JavaScript and returns a promise. With async and await "
     "you can write asynchronous code that reads top to bottom: const response = await "
     "fetch('/api/posts/'); const posts = await response.json();\n\nCheck response.ok before using "
     "the data, because fetch only rejects on network errors, not on 404 or 500 responses. Wrap calls "
     "in try and catch to handle failures, and send JSON with method: 'POST', a Content-Type header "
     "and a JSON.stringify body. For Django, include the CSRF token header on unsafe requests."),
    ('CSS Flexbox vs Grid', 'Web Development', ['css', 'frontend', 'bootstrap'],
     'One-dimensional rows and columns versus two-dimensional layouts.',
     "Flexbox lays items out in one direction, a row or a column. It is ideal for navbars, button "
     "groups and centring things: display: flex with justify-content and align-items handles most "
     "cases. CSS Grid works in two dimensions at once, rows and columns together, which suits whole "
     "page layouts and card galleries.\n\nThey combine well: a grid for the page and flexbox inside "
     "each card. Bootstrap's grid is built on flexbox, and media queries let either layout adapt "
     "from phone to desktop for a responsive design."),

    # --- Career ------------------------------------------------------------------
    ('Writing a Developer Resume That Gets Interviews', 'Career', ['career', 'resume', 'interviews'],
     'Show impact with specific, truthful bullet points about real projects.',
     "Recruiters skim a resume in seconds, so every bullet should show what you built and why it "
     "mattered. Start with a strong verb, name the technologies, and include a concrete result where "
     "you can: 'Built a Django blog with PostgreSQL and a TF-IDF recommendation engine'.\n\nOnly "
     "claim what you can explain in an interview, because every line is a potential question. Link to "
     "your GitHub, keep the resume to one page early in your career, and tailor the projects you "
     "highlight to each job description."),
    ('A Learning Roadmap for Backend Developers', 'Career', ['career', 'learning', 'backend'],
     'Python, a web framework, SQL, Git, testing and deployment, in that order.',
     "Backend development is easier to learn in layers. Start with one language, such as Python, "
     "until loops, functions and classes feel natural. Then learn a web framework like Django, how "
     "HTTP requests and responses work, and SQL with a real database such as PostgreSQL.\n\nAlongside "
     "that, use Git for every project, write tests, and learn to deploy with Docker. Build a few "
     "complete projects rather than many tutorials, because finishing something teaches the parts "
     "tutorials skip."),
]
