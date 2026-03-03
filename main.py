<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="UTF-8" />
 <meta name="viewport" content="width=device-width, initial-scale=1.0" />
 <title>Library Management System</title>
 <style>
 * { margin: 0; padding: 0; box-sizing: border-box; font-family: "Poppins", sans-serif; }
 body { background: linear-gradient(135deg, #f3f4f6, #e0e7ff); min-height: 100vh; display: flex; flex-dir nav { width: 100%; background-color: #1e3a8a; display: flex; justify-content: space-between; align-items nav .logo { color: #fff; font-size: 1.6rem; font-weight: 600; }
 nav ul { list-style: none; display: flex; gap: 25px; }
 nav ul li a { color: white; text-decoration: none; font-size: 1rem; transition: color 0.3s; }
 nav ul li a:hover { color: #ffd700; }
 header { text-align: center; margin: 50px 20px 30px; }
 header h1 { font-size: 2.8rem; color: #2b2b52; text-shadow: 1px 1px 3px rgba(0,0,0,0.1); }
 header p { font-size: 1.1rem; color: #555; margin-top: 10px; }
 .search-bar { margin: 30px 0; display: flex; justify-content: center; align-items: center; width: 100%;  .search-bar input { width: 300px; padding: 12px 15px; border: 2px solid #1e3a8a; border-radius: 25px 0 0 .search-bar button { background-color: #1e3a8a; color: white; padding: 12px 20px; border: none; border-r .search-bar button:hover { background-color: #374fc7; }
 .genres { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 25px; width:  .genre-card { background-color: white; padding: 25px; border-radius: 15px; box-shadow: 0 4px 12px rgba(0 .genre-card:hover { transform: translateY(-10px); box-shadow: 0 8px 20px rgba(0,0,0,0.2); }
 .genre-card h3 { color: #1e3a8a; margin-bottom: 10px; font-size: 1.4rem; }
 .genre-card p { color: #555; font-size: 0.95rem; line-height: 1.5; }
 footer { margin-top: 50px; padding: 20px; background-color: #1e3a8a; color: white; text-align: center; w @media (max-width: 600px) {
 nav { flex-direction: column; gap: 10px; }
 nav ul { flex-direction: column; align-items: center; }
 .search-bar input { width: 200px; }
 header h1 { font-size: 2rem; }
 }
 </style>
</head>
<body>
 <nav>
 <div class="logo">■ LMS</div>
 <ul>
 <li><a href="#">Home</a></li>
 <li><a href="#">Search Books</a></li>
 <li><a href="#">Login</a></li>
 <li><a href="#">About</a></li>
 </ul>
 </nav>
 <header>
 <h1>Library Management System</h1>
 <p>Explore our vast collection of books across various genres</p>
 </header>
 <div class="search-bar">
 <input type="text" placeholder="Search for books..." />
 <button>Search</button>
 </div>
 <section class="genres">
 <div class="genre-card"><h3>Fiction</h3><p>Immerse yourself in imaginative worlds filled with adventure  <div class="genre-card"><h3>Non-Fiction</h3><p>Discover real stories, biographies, and insightful accoun <div class="genre-card"><h3>Science & Technology</h3><p>Learn about the wonders of science, innovation,  <div class="genre-card"><h3>History</h3><p>Explore the past and understand the events that shaped our wo <div class="genre-card"><h3>Biography</h3><p>Read about inspiring lives and achievements of remarkable i <div class="genre-card"><h3>Comics & Graphic Novels</h3><p>Enjoy visually captivating stories through il <div class="genre-card"><h3>Fantasy</h3><p>Dive into magical realms filled with mythical creatures and e <div class="genre-card"><h3>Self-Help</h3><p>Improve your life, habits, and mindset through practical wi </section>
 <footer>&copy; 2025 Library Management System | Designed by Jonathan Sabu</footer>
</body>
</html>
