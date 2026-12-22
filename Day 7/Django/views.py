
# Import Django's render shortcut. It combines a template and a context dictionary
# and returns an HttpResponse that the browser can display.
from django.shortcuts import render, redirect
from django.contrib import messages

# Import HttpResponse for possible direct HTTP responses in this view file.
# It is not currently used, but it is available for later examples.
from django.http import HttpResponse

# Import the application's database models from the local models.py file.
# Post supplies the post records for the index page, Category stores the data
# submitted by the create form, and Comment is available for future features.
from .models import Post, Category, Comment


def index(request):
#     # This function is called when Django receives a request for the index page.
#     # The request argument contains information such as the request method and data.

#     # Query the Post model to retrieve every Post record from the database.
#     # Post.objects is the model manager, and all() means "select all records".
    queryset = Post.objects.all()

#     # Render the index.html template and send the retrieved posts to it.
#     # Django will turn the 'posts' key into a variable named posts in the template.
    return render(request, 'index.html', context={'posts': queryset})

def create(request):
    # This function handles both opening the category form and submitting that form.

    # Check whether the submitted request is a POST request.
    # A GET request opens the page, while a POST request contains form data.
    if request.method == 'POST':
        # Create a variable for a validation message. It is optional and can be used
        # later to send an error message back to the create.html template.
        # error_message = None

        # Read the value entered in the form field whose name is "name".
        # request.POST contains the values submitted through an HTML form.
        name = request.POST.get('name')

        # Read the value entered in the form field whose name is "description".
        description = request.POST.get('description')

        # This commented validation example checks whether both fields are empty.
        # If validation fails, the create page is rendered again with an error message.
        if name == '' and description == '':
            error_message = "Please fill in all fields."
            return render(request, 'create.html', context={'error_message': error_message})

        elif name == '%' or description == '%':
            error_message = "Symbols are not allowed in the fields."
            return render(request, 'create.html', context={'error_message': error_message})

        # if name == '':
        #     error_message = " Title is Required"
        #     return render(request, 'create.html', context={'error_message': error_message})
        # if description == '':
        #     error_message = " Description is Required"
        #     return render(request, 'create.html', context={'error_message': error_message})
        
        # Construct a Category model object using the submitted name and description.
        # This step creates the object in Python but does not save it yet.
        category = Category(name=name, description=description)

        # Print the submitted values to the terminal for debugging purposes.
        # These output lines help developers confirm that the form values arrived correctly.
        print("Creating category with name:", name, "and description:", description)

        # Save the Category object to the database.
        # Django inserts a new row into the database table for Category.
        category.save()
        # category.objects.create(name=name, description=description)

        # Query all posts again so the index page can display the latest database data.
        posts = Post.objects.all()

        # Render index.html after creation and provide a success message for the template.
        # The context dictionary makes 'posts' and 'message' available in the template.
        return render(request, 'index.html', context={'posts': posts, 'message': 'Category created successfully!'})

    # This code runs for a non-POST request, usually when the student first visits
    # the page through a GET request. Render and display the create.html form.


    return render(request, 'create.html')


def create_post(request):
    if request.method == 'POST':
        # Read the values submitted in the form fields.
        Post.objects.create(
            title=request.POST.get('title'),
            category_id=request.POST.get('category'),
            content=request.POST.get('content')
        )
        messages.success(request, 'Post created successfully!')
        # return redirect('index')

    # For a GET request, retrieve all categories to populate the dropdown in the form.
    categories = Category.objects.all()
    return render(request, 'create_post.html', context={'categories': categories})


def update_post(request, post_id):
    # Retrieve the post to be updated based on the provided post_id.
    post = Post.objects.get(id=post_id)

    if request.method == 'POST':
        # Update the post's title, category, and content with the submitted values.
        post.title = request.POST.get('title')
        post.category_id = request.POST.get('category')
        post.content = request.POST.get('content')
        post.save()  # Save the changes to the database.

        messages.success(request, 'Post updated successfully!')
        return redirect('index')  # Redirect to the index page after updating.

    # For a GET request, retrieve all categories to populate the dropdown in the form.
    categories = Category.objects.all()
    return render(request, 'update_post.html', context={'post': post, 'categories': categories})