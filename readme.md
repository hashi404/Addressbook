# Address Book CLI

A simple command-line address book application built with Python and MySQL.

## Features
- Add contact
- View contacts
- Search contact
- Update contact
- Delete contact

## Technologies Used
- Python
- MySQL
- mysql-connector-python

## Requirements
- Python 3.x
- MySQL Server
- pip

## Installation

1. Clone the repository:
```bash
git clone https://github.com/hashi404/Addressbook.git
cd Addressbook
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your database environment variables.

## Environment Variables

Create your local `.env` file or set these values in your system:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=mydatabase
```

## Run the project

```bash
python addressbook.py
```

## Menu
1. Add
2. View
3. Search
4. Update
5. Delete
6. Exit