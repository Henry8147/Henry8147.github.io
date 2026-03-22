#!/usr/bin/env python3
"""
Fireworks animation using Python's turtle graphics.
Simulates multiple fireworks launching and exploding with gravity effect.
"""

import turtle
import random
import math

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Fireworks Show")
screen.setup(width=800, height=600)

# Hide default turtle
turtle.hideturtle()
turtle.speed(0)
turtle.tracer(0, 0)  # Turn off animation for instant drawing

# Create a turtle for drawing particles
particle_turtle = turtle.Turtle()
particle_turtle.hideturtle()
particle_turtle.speed(0)

# Create a turtle for drawing trails
trail_turtle = turtle.Turtle()
trail_turtle.hideturtle()
trail_turtle.speed(0)

# Particle class
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(5, 12)
        self.life = 100  # Lifespan in frames
        self.size = random.uniform(1.5, 3.5)
        self.trail = []
        self.max_trail = 5

    def update(self):
        # Apply gravity
        self.vy -= 0.2

        # Update position
        self.x += self.vx
        self.y += self.vy

        # Add current position to trail
        self.trail.append((self.x, self.y))
        if len(self.trail) > self.max_trail:
            self.trail.pop(0)

        # Decrease life
        self.life -= 1

    def draw(self):
        if self.life <= 0:
            return False

        # Draw trail
        if len(self.trail) > 1:
            trail_turtle.penup()
            for i, (tx, ty) in enumerate(self.trail):
                # Fade trail based on age
                alpha = i / len(self.trail)
                trail_color = self.color
                trail_turtle.color(trail_color)
                trail_turtle.goto(tx, ty)
                trail_turtle.pendown() if i == 0 else None
                trail_turtle.dot(self.size * alpha)
            trail_turtle.penup()

        # Draw particle
        particle_turtle.color(self.color)
        particle_turtle.goto(self.x, self.y)
        particle_turtle.dot(self.size)

        return True

# Firework class
class Firework:
    def __init__(self):
        self.x = random.randint(-350, 350)
        self.y = -280
        self.color = random.choice(["red", "orange", "yellow", "green", "cyan", "magenta", "white", "pink"])
        self.particles = []
        self.exploded = False
        self.vy = random.uniform(8, 12)  # Launch speed
        self.size = 3

    def update(self):
        if not self.exploded:
            # Move upward
            self.y += self.vy
            self.vy -= 0.2  # Gravity

            # Draw rocket
            particle_turtle.color("white")
            particle_turtle.goto(self.x, self.y)
            particle_turtle.dot(self.size)

            # Random chance to explode
            if self.vy < 0 or random.random() < 0.02:
                self.explode()
        else:
            # Update particles
            for particle in self.particles[:]:
                particle.update()
                if not particle.draw():
                    self.particles.remove(particle)

    def explode(self):
        self.exploded = True
        # Create explosion particles
        num_particles = random.randint(50, 150)
        for _ in range(num_particles):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 8)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            particle = Particle(self.x, self.y, self.color)
            particle.vx = vx
            particle.vy = vy
            particle.size = random.uniform(1.0, 2.5)
            self.particles.append(particle)

# Main fireworks list
fireworks = []
frame_count = 0

# Function to draw stars in background
def draw_stars():
    star_turtle = turtle.Turtle()
    star_turtle.hideturtle()
    star_turtle.speed(0)
    star_turtle.penup()
    star_turtle.color("white")

    for _ in range(100):
        x = random.randint(-400, 400)
        y = random.randint(-300, 300)
        size = random.uniform(0.1, 0.5)
        star_turtle.goto(x, y)
        star_turtle.dot(size)

# Draw stars
draw_stars()

# Main animation loop
def animate():
    global frame_count

    # Clear previous frame
    particle_turtle.clear()
    trail_turtle.clear()

    # Occasionally add a new firework
    if frame_count % 30 == 0 and len(fireworks) < 10:
        fireworks.append(Firework())

    # Update and draw all fireworks
    for firework in fireworks[:]:
        firework.update()

        # Remove if exploded and all particles are gone
        if firework.exploded and len(firework.particles) == 0:
            fireworks.remove(firework)

    # Update screen
    turtle.update()

    # Increment frame count
    frame_count += 1

    # Continue animation
    if frame_count < 1000:  # Run for ~1000 frames
        screen.ontimer(animate, 30)  # ~30ms per frame
    else:
        # Restart animation
        frame_count = 0
        fireworks.clear()
        screen.ontimer(animate, 1000)

# Start animation
animate()

# Keep window open
screen.mainloop()