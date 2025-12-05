const API_BASE = '/api';   

async function fetchUsers() {
    const response = await fetch(`${API_BASE}/users`);   
    const data = await response.json();   
    return data;   
}

async function createUser(name, email) {
    const response = await fetch(`${API_BASE}/users`, {   
        method: 'POST',   
        headers: {   
            'Content-Type': 'application/json',   
        },
        body: JSON.stringify({ name, email }),   
    });
    return response.json();   
}

function displayUsers(users) {
    const container = document.getElementById('users');   
    container.innerHTML = '';   
    
    users.forEach(user => {
        const div = document.createElement('div');   
        div.className = 'user-card';   
        div.innerHTML = `   
            <h3>${user.name}</h3>   
            <p>${user.email}</p>   
        `;
        container.appendChild(div);   
    });
}

function validateEmail(email) {
    const pattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;   
    return pattern.test(email);   
}

document.addEventListener('DOMContentLoaded', async () => {
    const users = await fetchUsers();   
    displayUsers(users);   
});
