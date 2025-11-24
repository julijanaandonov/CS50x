# Jules Nails Salon Booking System

A  web-based booking system for nail salons built with Flask, SQLite, and modern web technologies.

## Video

- https://youtu.be/NMyi37tbdMc

## Installation

1. Clone the repository
2. Install requirements
3. Run the application
4. Access at http://localhost:5000

## Admin Access

- URL: /admin/login
- Password: JulesNails2025

## What is This Project?

This is a web-based booking system I built for a nail salon. You know how it is—a salon owner spends half their day on the phone, texting, and emailing to schedule appointments. This system fixes that. It lets customers book their appointments directly through a website, 24/7, while giving the salon owner a clean, powerful dashboard to manage everything.

It's a complete, full-stack web application built with **Flask** (a Python framework), uses an **SQLite** database, and looks great on any device, from a phone to a desktop computer.

## Project structure

Let me break down the main pieces of the project and the thinking behind them.

### The Brain: `app.py`

This is the main engine of the entire application. It's a Flask app that handles everything from showing web pages to talking to the database. Here are some of the cool things it does:

*   **Sets Up the Database:** When you first run it, it automatically creates the database with two main tables: one for the **services** (like "Gel Manicure," €25) and one for all the **bookings**. It even pre-populates the salon's service menu so it's ready to go immediately.
*   **Handles the Booking Logic:** This was the trickiest part. I didn't want two customers to be able to book the same time slot. So, I wrote functions like `is_time_available()` and `calculate_available_times()` that check the existing bookings before confirming a new one. It generates available times between 8 AM and 5 PM and intelligently blocks out slots that are already taken.
*   **Powers the Admin Dashboard:** It serves all the data for the admin panel—today's appointments, total revenue, and all the bookings. It also handles the secure login and lets the admin update a booking's status (e.g., from "confirmed" to "completed") with a single click.
*   **Provides a JSON API:** The front-end needs to get available times without reloading the page. I built a simple API endpoint (`/api/available-times/<date>`) that the JavaScript can call to fetch this data dynamically.

**Why I Built It This Way:** I chose SQLite because it's perfect for a project of this scale—it's simple, file-based, and doesn't require a separate database server. For the booking logic, I prioritized preventing double-bookings above all else, which is why the time-checking functions are so central.

### The Look and Feel: The HTML Templates

These files control what you actually see in your browser. I used **Jinja2** (Flask's templating language) to make them dynamic and **Bootstrap 5** to make them look professional and work on mobile.

*   **`base.html`:** This is the skeleton of every page. It contains the common stuff: the navigation bar at the top (with the "Jules Nails" logo), the CSS and JavaScript links, and the footer. Every other page "extends" this one, so I only had to write the header and footer once. A huge time-saver!
*   **`index.html`:** The homepage. It's designed to be welcoming and get people to book an appointment quickly. It shows a preview of the services and has a big, friendly "Book Appointment" button.
*   **`book.html`:** This is the core of the customer experience. The form has a few smart features:
    *   The **time slot dropdown is disabled until you pick a date**. Once you pick a date, it uses JavaScript to fetch the available times from the API and populates the list. This makes the interface feel fast and modern.
    *   It includes **client-side validation** (e.g., "This email looks wrong") so users get immediate feedback.
    *   If you forget a field and get an error, the form remembers what you typed so you don't have to start over.
*   **`admin_dashboard.html`:** This is the salon owner's command center. It shows key stats at a glance (total bookings, today's appointments, revenue) and a filterable table of all bookings. The owner can change the status of any appointment directly from this table, and the page updates instantly without reloading, thanks to a little bit of JavaScript magic.

**Design Choices:** I used a "progressive disclosure" approach on the booking form. You only see relevant options as you go, which prevents confusion. For the admin panel, I made the conscious choice to do filtering on the server-side. While client-side filtering is faster for small lists, server-side is more robust and can handle a growing number of bookings without slowing down the user's browser.

### Making It Pretty and Interactive: `style.css` & `script.js`

*   **`style.css`:** This is my custom styling. While Bootstrap does most of the heavy lifting, I used this file to create a unique color scheme (those purples and lilacs) and to add subtle hover effects and shadows to make the interface feel more polished and alive.
*   **`script.js`:** This file adds the "sprinkles of interactivity." It handles the phone number formatting (automatically adding spaces as you type), makes the alert messages fade out after a few seconds, and contains the `SalonAPI` class—a neat little wrapper I wrote to make all the communication with the server's API cleaner and more organized.

## Challenges

1.  **Preventing Double-Bookings:** This was priority number one. My solution was to treat the database as the single source of truth. Every time a customer tries to book, the server checks the database for existing appointments at that time *before* saving the new one. The available times shown are dynamically generated by excluding all already-booked slots.

2.  **Creating a Smooth User Flow:** I didn't want customers getting lost or frustrated. I designed the booking process to be a clear, linear path: Pick a Service -> Enter Your Details -> Choose a Date -> See Available Times -> Confirm. The instant confirmation page at the end gives them peace of mind.

3.  **Building a Useful Admin Tool:** It's not enough to just take bookings; the owner needs to manage them. The dashboard had to be more than just a list. By adding filtering, quick-status updates, and revenue tracking, I turned it into a genuine business management tool.

## Conclusion

This isn't just a simple website; it's a complete tool that solves a real business problem. It saves time for the salon owner and provides a modern, convenient experience for their customers. I'm really proud of how it turned out—it's robust, good-looking, and, most importantly, it actually works like you'd expect it to.






