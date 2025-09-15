import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shatter Click 💥")
clock = pygame.time.Clock()     #Frame rate

def random_color():
    return (random.randint(30, 230), random.randint(30, 230), random.randint(30, 230))

bg_color = random_color()
cracks = []
INITIAL_LIFE = 20   #how long the shatter stays on

#shatter noise
break_sound = None
try:
    pygame.mixer.init()
    break_sound = pygame.mixer.Sound("break.wav")
except Exception:
    #If no sound
    break_sound = None


#Floating text
font = pygame.font.Font(None, 35)
text_surface = font.render("CLICK ME!", True, (255, 255, 0))  #yellow
text_rect = text_surface.get_rect()

#starting position
text_rect.x = random.randint(50, WIDTH - 150)
text_rect.y = random.randint(50, HEIGHT - 50)

#Random velocity
dx = random.choice([-8, -7, 7, 8])
dy = random.choice([-8, -7, 7, 8])


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            #Change background on each click
            bg_color = random_color()
            #play sound
            if break_sound:
                break_sound.play()
            #Crack lines
            for _ in range(40):
                end_x = random.randint(0, WIDTH)
                end_y = random.randint(0, HEIGHT)
                cracks.append({
                    "start": (x, y),
                    "end": (end_x, end_y),
                    "life": INITIAL_LIFE,
                    "init_life": INITIAL_LIFE,
                    "bg": bg_color,          #Line fades into it
                    "width": random.randint(1, 3)
                })

                    # Move floating text
    text_rect.x += dx
    text_rect.y += dy

    # Bounce off edges
    if text_rect.left <= 0 or text_rect.right >= WIDTH:
        dx = -dx
    if text_rect.top <= 0 or text_rect.bottom >= HEIGHT:
        dy = -dy

    #draw
    screen.fill(bg_color)

    #draw cracks and age them (fade by interpolating toward the captured bg color)
    for crack in cracks[:]:  #Iterate over a shallow copy so we can remove
        life = crack["life"]
        t = life / crack["init_life"]  # from 1 -> 0
        bg = crack["bg"]
        #Color fades from black to the new color
        color = tuple(int(bg[i] * (1 - t)) for i in range(3))
        pygame.draw.line(screen, color, crack["start"], crack["end"], crack["width"])

        #Fade it
        crack["life"] -= 1
        #Shrinking the line as it fades
        crack["width"] = max(1, int(crack["width"] * (life / crack["init_life"])))

        if crack["life"] <= 0:
            cracks.remove(crack)

    # Draw floating text on top
    screen.blit(text_surface, text_rect)


    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()