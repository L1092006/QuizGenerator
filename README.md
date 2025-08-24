Web App for Generating Quizzes
#### Video demo: https://youtu.be/I8vIFIlhVjc
#### Description:
Hello! This is a Python-based web application that uses the Flask framework, whereby users can create questions on anything that comes into their mind and then be able to download them. We will generate questions using the OpenAI API, and this will be super friendly for users to use.

## Introduction
The Quiz Generator Web Application caters to all kinds of users, be it a teacher, student, or simply a quiz enthusiast; the idea is to build or fill out quizzes within an incredibly short time. You decide on the topic, select how many questions, and it develops those for you. In addition, it allows different types of languages and downloadable quizzes offline.

## Features
- **Quiz Generation**: Provide the topic and the number of questions, and it will use the OpenAI API to build a quiz for you in an instant! Abracadabra!
- **Language Support**: You can create quizzes in multiple languages. Thus, English, Vietnamese, or your own inserted language is at your discretion.
- **Downloadable Content**: Once your quiz is ready, you can download it as a text file. Perfect for sharing or printing.
- **User-Friendly Interface: Application is easy to use-just follow the prompts and go, and out comes your quiz.
- Real Time Feedback: When you take the quiz, you get instant feedback as you make a choice. Correct answers are green; incorrect answers are red. The score is updated real time.
- **Interactive Quiz-Taking**: This application gives you the ability to take quizzes interactively. Questions appear, along with answer buttons. Click an answer to see if you're right or wrong, and your score updates instantly.
- **View Appearance Tuning**: The application contains a CSS file that is responsible for tuning the appearance of views.

## Installation
The following steps will get the app running.
1. Clone the repository to your local machine using `git clone <repository_url>.
2. Execute `cd <project_directory>` to change into the project directory.
3. Install the dependencies by running the command `pip install -r requirements.txt`.
4. Opening up `app.py` and replacing the `YOUR_API_KEY` placeholder with your actual OpenAI API Key.
5. Execute the application with `python app.py`, then open your browser and navigate to `http://127.0.0.1:5000` and the application will be ready to use.

## Usage
Using the application is pretty easy as:
1. Open any web application in the browser.
2. Provide the topic and the number of questions.
3. Indicate the language the quiz is in. If you choose "Other Language," you can indicate which one in the field provided.
4. Clicking the "Generate" button will produce your quiz that will then appear on-screen.
5. Preview the questions and download them using the "Download" button.
6. Click "Let's quizzes!" and you can quiz yourself. The answers will appear instantly.

File List
- **app.py**: This contains all Flask routes and functions that have been responsible for generating quizzes; it also takes user input, discusses with the OpenAI API, and finally manages sessions.
- **templates/**: Holds the HTML templates for the application.
- **layout.html**: The base layout that includes the navigation bar and main content area.
- **index.html:** To this, you are to input the topic, number of questions, and the language.
- **answer.html**: Shows the generated quiz questions so you can view and download the quizzes.
- **quizzes.html** Here's the page where one is taking the quizzes and seeing their score.
- **static/**: Holds static files such as CSS and JavaScript.
- **style.css**: This gives the CSS styling for the application. Most of the styles here pertain to the navigation bar, questions, and answers.
- **requirements.txt**: contains all the dependencies required for this project.

## Design Choices
- **Flask Framework**: We chose Flask because it is simple, easy, and ideal for web application development. Since it is lightweight and flexible, it makes development and deployment quite easy.
- **OpenAPI: We use the OpenAI API for generating quiz questions. This is a powerful tool that is able to generate high-quality quiz questions in a wide array of topics.
- **Session Management**: We've used Flask-Session to manage user sessions and store quiz data. It helps in keeping your data safe and also accesses different pages.
Error Handling: Added error handling for the events of invalid inputs or API request failure. This will ensure a seamless user experience.
It uses Bootstrap for responsive design; that means it is going to look great on desktops, tablets and phones.
- **Custom Styling**: With this application is a custom CSS file which you can edit to your heart's content on all aspects.

## Conclusion
Web App Quiz Generator: easy-to-use, multilingual, immediate feedback web app for the creation of quizzes on various subjects, with or without the help of the OpenAI API for good quality questions, downloadable content, and online interactive quiz taking. In the continuing process, the following changes can be made: make it more personalized; come up with a better UI; and offer added functionalities, such as analytics or user accounts.

## Acknowledgments
- **OpenAI**: An online service for quiz generation through its API. Using APIs from different powerful language models, this application can generate meaningful and quality questions.
- **Flask**: The web framework used for developing this application. Because of Flask's lightweight and flexible nature, it would act very well in web development.
- **Bootstrap**: Front-end framework used to style this application; make sure to assure that any device displays the app responsively.

