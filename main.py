from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route('/users', methods=['GET'])
def get_users():

    users = [
        {
            "id": 1,
            "name": "Niveta",
            "email": "Niveta@gmail.com",
            "phone": "9876543210",
            "website": "Niveta.com"
        },
        {
            "id": 2,
            "name": "tarun",
            "email": "tarun@gmail.com",
            "phone": "9647363830",
            "website": "tarun.com"
        }
    ]

    return jsonify(users)


# application form api
@app.route('/submit-application', methods=['POST'])
def submit_application():

    # get frontend data
    data = request.json

    # print in terminal
    print("\n===== APPLICATION DATA =====")
    print("Name:", data['name'])
    print("Email:", data['email'])
    print("Age:", data['age'])
    print("Gender:", data['gender'])
    print("Phone:", data['phone'])

    return jsonify({
        "message": "Application Submitted Successfully"
    })


if __name__ == '__main__':
    app.run(debug=True)