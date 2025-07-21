from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_contact_secret_key'

contacts_data = [
    {
        "id": 1,
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "123-456-7890",
        "address": "123 Main St",
        "city": "New York",
        "notes": "Met at conference"
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "098-765-4321",
        "address": "456 Oak Ave",
        "city": "Los Angeles",
        "notes": "Client from 2022"
    },
    {
        "id": 3,
        "name": "Peter Jones",
        "email": "peter.jones@example.com",
        "phone": "555-111-2222",
        "address": "789 Pine Ln",
        "city": "New York",
        "notes": "Family friend"
    }
]

next_contact_id = len(contacts_data) + 1 if contacts_data else 1

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/contacts')
def contact_list():
    city_filter = request.args.get('city', '').strip().title()
    
    filtered_contacts = []
    if city_filter:
        filtered_contacts = [c for c in contacts_data if c['city'] == city_filter]
    else:
        filtered_contacts = contacts_data
    
    all_cities = sorted(list(set(c['city'] for c in contacts_data)))
    
    return render_template('contact_list.html', 
                           contacts=filtered_contacts, 
                           all_cities=all_cities,
                           selected_city=city_filter)

@app.route('/contact/<int:contact_id>')
def contact_detail(contact_id):
    contact = next((c for c in contacts_data if c['id'] == contact_id), None)
    if contact:
        return render_template('contact_detail.html', contact=contact)
    flash('Contact not found!', 'danger')
    return redirect(url_for('contact_list'))

@app.route('/add_contact', methods=['GET', 'POST'])
def add_contact():
    global next_contact_id

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()
        city = request.form.get('city', '').strip()
        notes = request.form.get('notes', '').strip()

        if not name or not email:
            flash("Name and Email are required!", 'danger')
            return render_template('add_contact.html', 
                                   name=name, email=email, phone=phone, 
                                   address=address, city=city, notes=notes)
        
        new_contact = {
            "id": next_contact_id,
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "city": city,
            "notes": notes
        }
        contacts_data.append(new_contact)
        next_contact_id += 1

        flash("Contact added successfully!", 'success')
        return redirect(url_for('contact_list'))

    return render_template('add_contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5014)