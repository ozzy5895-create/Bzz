import pygame
import random
import os, sys
from pathlib import Path

#check
def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return str(base_path / relative_path)

# Initialize
pygame.init()
pygame.font.init()
#coordinates
x_value = 0
y_value = 0

#font
font = pygame.font.SysFont("Arial", 50)

#colors

red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
black = (0,0,0)
white = (255,255,255)
peach_wall = (255, 229, 204)
peach_floor = (222, 170, 135)
store_wall = (90, 90, 90)
store_floor = (170, 170, 170)
brown = (120, 72, 32)
yellow = (255, 215, 0)

# Screen
WIDTH, HEIGHT = 1500, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Philips")

#images

bad_egg = pygame.image.load(resource_path("images/Bad_Egg.png")).convert_alpha()
casa = pygame.image.load(resource_path("images/Casa.png")).convert_alpha()
philips = pygame.image.load(resource_path("images/Philips.png")).convert_alpha()
door_store = pygame.image.load(resource_path("images/Door_Store.png")).convert_alpha()
stove = pygame.image.load(resource_path("images/Stove.png")).convert_alpha()
oven = pygame.image.load(resource_path("images/Oven.png")).convert_alpha()
egg = pygame.image.load(resource_path("images/Egg.png")).convert_alpha()
sun_egg = pygame.image.load(resource_path("images/Sun_Egg.png")).convert_alpha()

door_1 = pygame.image.load(resource_path("images/Door_1.png")).convert_alpha()
door_2 = pygame.image.load(resource_path("images/Door_2.png")).convert_alpha()
door_3 = pygame.image.load(resource_path("images/Door_3.png")).convert_alpha()

#location
outside = True
in_casa = False

#resize

casa = pygame.transform.scale(casa, (1600, 800))
door_store = pygame.transform.scale(door_store, (1600, 800))
sun_egg = pygame.transform.scale(sun_egg, (700,400))
door_1 = pygame.transform.scale(door_1, (2100,1300))
door_2 = pygame.transform.scale(door_2, (2100,1300))
door_3 = pygame.transform.scale(door_3, (2100,1300))
casa_door_image = pygame.transform.scale(door_1, (1700,800))
casa_door2_image = pygame.transform.scale(door_2, (1700,800))
casa_door3_image = pygame.transform.scale(door_3, (1700,800))

#door store
door_store_x = -1500
door_store_y = HEIGHT - 690

#ovens
oven = pygame.transform.scale(oven, (int(oven.get_width() * 2), int(oven.get_height() * 2)))
oven_x = WIDTH - oven.get_width() - 40
oven_y = HEIGHT - 200 - oven.get_height()

stove = pygame.transform.scale(stove, (int(stove.get_width() * 9), int(stove.get_height() * 9)))

# Adjust these values to match the visible oven
oven_rect = pygame.Rect(
    oven_x + 950,
    oven_y + 600,
    oven.get_width() - 1170,
    oven.get_height() - 600
)



#casa stuff
casa_x = (WIDTH - casa.get_width()) // 2
casa_y = (HEIGHT - 740)

philips_x = (WIDTH - philips.get_width()) // 2
philips_y = (HEIGHT - philips.get_height() - 70)

#casa door
casa_door1 = False
casa_door2 = False
casa_door3 = False

#bad_egg
bad_egg_x = 0
bad_egg_y = 0

def egg_spawn():
    global bad_egg_x, bad_egg_y

    right = casa_x 
    left = door_store_x + door_store.get_width() - 1000

    # make sure left is smaller
    if left > right:
        left, right = right, left

    bad_egg_x = random.randint(left, right)
    bad_egg_y = HEIGHT - 425

#enter
can_enter = True

#jumping
philips_ground_y = HEIGHT - 450
philips_y = philips_ground_y

jump_velocity = 0
gravity = 0.8
is_jumping = False

def is_aligned():
    philips_center = philips_x + philips.get_width() // 2
    casa_center = casa_x + casa.get_width() // 2

    return abs(philips_center - casa_center) <= 10

def enter():
    
    if outside and is_aligned():
        draw_e_button()

    elif in_casa:
        draw_e_button()

    elif in_store:
        draw_e_button()

    elif outside and is_at_store():
        draw_e_button()

    elif using_stove:
        draw_e_button()

def egg_collision():
    global bad_egg_x, bad_egg_y, num_of_eggs

    philips_rect = pygame.Rect(
        philips_x + 275,
        philips_y + 115,
        philips.get_width() - 550,
        philips.get_height() - 230
    )

    egg_rect = pygame.Rect(
        bad_egg_x + 275,
        bad_egg_y + 115,
        bad_egg.get_width() -550,
        bad_egg.get_height() -230
    )

    # Draw collision boxes (red border)
    #pygame.draw.rect(screen, (255, 0, 0), philips_rect, 3)
    #pygame.draw.rect(screen, (255, 0, 0), egg_rect, 3)

    if philips_rect.colliderect(egg_rect):
        # only trigger when jumping on it
        if jump_velocity > 0:
            egg_spawn()
            num_of_eggs += 1
            return True
            

    return False

#selling doors
sold1 = False
sold2 = False
sold3 = False

def draw_price_tag(x, y, price, sold):
    # Sign
    pygame.draw.rect(screen, (240, 220, 170), (x, y, 150, 60), border_radius=8)
    pygame.draw.rect(screen, black, (x, y, 150, 60), 3, border_radius=8)

    if sold:
        text = font.render("SOLD", True, red)
        text_rect = text.get_rect(center=(x + 75, y + 30))
        screen.blit(text, text_rect)
    else:
        # Sun egg
        small_egg = pygame.transform.scale(sun_egg, (120, 75))
        screen.blit(small_egg, (x + 55, y - 6))

        # Price
        text = font.render(str(price), True, black)
        screen.blit(text, (x + 20, y))

#transitions
def iris_close():
    radius = max(WIDTH, HEIGHT)

    while radius > 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # Draw the current scene first
        draw_scene()

        # Black overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 255))

        # Transparent hole
        pygame.draw.circle(
            overlay,
            (0, 0, 0, 0),
            (WIDTH // 2, HEIGHT // 2),
            radius
        )

        screen.blit(overlay, (0, 0))

        pygame.display.flip()
        clock.tick(60)

        radius -= 25

def iris_open():
    radius = 0
    max_radius = max(WIDTH, HEIGHT)

    while radius < max_radius:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # Draw the inside scene
        draw_scene()

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 255))
        pygame.draw.circle(overlay, (0, 0, 0, 0),
                           (WIDTH // 2, HEIGHT // 2), radius)

        screen.blit(overlay, (0, 0))
        pygame.display.flip()
        clock.tick(60)

        radius += 25

def door_transition(door_color, arrow_color, destination):
    global in_store, outside, in_casa

    left_width = WIDTH // 2
    right_width = WIDTH - left_width
    center_y = HEIGHT // 2

    # Create full door image
    full_door = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    full_door.fill(door_color)

    # Draw upward arrow
    pygame.draw.polygon(
        full_door,
        arrow_color,
        [
            (WIDTH//2, center_y - 120),
            (WIDTH//2 - 90, center_y - 20),
            (WIDTH//2 - 35, center_y - 20),
            (WIDTH//2 - 35, center_y + 90),
            (WIDTH//2 + 35, center_y + 90),
            (WIDTH//2 + 35, center_y - 20),
            (WIDTH//2 + 90, center_y - 20)
        ]
    )

    # Split doors
    left_door = full_door.subsurface(
        pygame.Rect(0, 0, left_width, HEIGHT)
    ).copy()

    right_door = full_door.subsurface(
        pygame.Rect(left_width, 0, right_width, HEIGHT)
    ).copy()

    # -------------------------
    # CLOSE
    # -------------------------
    pos = 0

    while pos <= left_width:
        draw_scene()

        screen.blit(left_door, (pos - left_width, 0))
        screen.blit(right_door, (WIDTH - pos, 0))

        pygame.display.flip()
        clock.tick(60)

        pos += 10

    # -------------------------
    # CHANGE ROOM
    # -------------------------

    if destination == "store":
        outside = False
        in_store = True
        in_casa = False

    elif destination == "outside":
        outside = True
        in_store = False
        in_casa = False

    elif destination == "casa":
        outside = False
        in_store = False
        in_casa = True

    # -------------------------
    # OPEN
    # -------------------------
    pos = left_width

    while pos >= 0:
        draw_scene()

        screen.blit(left_door, (pos - left_width, 0))
        screen.blit(right_door, (WIDTH - pos, 0))

        pygame.display.flip()
        clock.tick(60)

        pos -= 10

#true/false
using_stove = False
in_store = False


#door store
def is_at_store():
    philips_center = philips_x + philips.get_width() // 2
    store_center = door_store_x + door_store.get_width() // 2

    return abs(philips_center - store_center) <= 10

def draw_e_button():
    pygame.draw.rect(screen, white, (20, 20, 50, 50), border_radius=6)
    pygame.draw.rect(screen, black, (20, 20, 50, 50), 2, border_radius=6)

    e_text = font.render("E", True, black)
    e_rect = e_text.get_rect(center=(45, 45))
    screen.blit(e_text, e_rect)

def draw_num(num, x, y):
    
    pygame.draw.rect(screen, white, (x, y, 50, 50), border_radius=6)
    pygame.draw.rect(screen, black, (x, y, 50, 50), 2, border_radius=6)
            
    one_text = font.render(f"{num}", True, black)
    one_rect = one_text.get_rect(center=(x+25, y+25))
    screen.blit(one_text, one_rect)

    
def draw_sun_egg(x,y):        
    screen.blit(sun_egg, (x,y))

#Drawing Scene
def draw_scene():
    if outside:
        screen.fill(blue)
        pygame.draw.rect(screen, green, (0, HEIGHT - 200, WIDTH, 200))
        screen.blit(casa, (casa_x, casa_y))

        #door
        if casa_door1:
            screen.blit(casa_door_image, (casa_x - 50, casa_y + 96))

        if casa_door2:
            screen.blit(casa_door2_image, (casa_x - 50, casa_y + 96))

        if casa_door3:
            screen.blit(casa_door3_image, (casa_x - 50, casa_y + 96))

        screen.blit(door_store, (door_store_x, door_store_y))
        
        screen.blit(bad_egg, (bad_egg_x, bad_egg_y))
        screen.blit(philips, (philips_x, philips_y))

    if in_casa:
        screen.fill(peach_wall)
        pygame.draw.rect(screen, peach_floor, (0, HEIGHT - 200, WIDTH, 200))

        # Oven on the right
        oven_x = WIDTH - 1000
        oven_y = HEIGHT - 650

        screen.blit(oven, (oven_x, oven_y))

        screen.blit(philips, (philips_x, philips_y))

    if using_stove:
        screen.fill(peach_floor)
        screen.blit(stove, (-2250,-1200))
        draw_num(1,470,270)
        draw_num(2,940,270)
        draw_num(3,480,680)
        draw_num(4,940,680)

    if in_store:
        screen.fill(store_wall)
        pygame.draw.rect(screen, store_floor, (0, HEIGHT - 200, WIDTH, 200))
        screen.blit(door_1, (-700, 80))
        screen.blit(door_2, (-300, 80))
        screen.blit(door_3, (130, 80))

        #prices (x,y,price)
        draw_price_tag(280,120,50,sold1)
        draw_price_tag(675,120,100,sold2)
        draw_price_tag(1100,120,200,sold3)

        draw_num(1,330,195)
        draw_num(2,725,195)
        draw_num(3,1150,195)

        




#score
num_of_eggs = 0
num_of_sun_eggs = 0
def eggs():
    #Normal Egg
    screen.blit(egg, (-280,750))
    text = font.render(f"x{num_of_eggs}", True, (255, 255, 255))
    screen.blit(text, (90,900))

    #Sun Egg
    scaled_sun_egg = pygame.transform.scale(sun_egg, (350,200))
    screen.blit(scaled_sun_egg, (100,830))
    text = font.render(f"x{num_of_sun_eggs}", True, (255, 255, 255))
    screen.blit(text, (350,900))

egg1 = 0
egg2 = 0
egg3 = 0
egg4 = 0

# Clock
clock = pygame.time.Clock()

#Music
pygame.mixer.music.load(resource_path("music/main_song.mp3"))
pygame.mixer.music.set_volume(0.5)  # Volume: 0.0 to 1.0
pygame.mixer.music.play(-1)         # -1 means loop forever


egg_spawn_timer = 0
egg_spawn_delay = random.randint(60, 180)
# Main loop
running = True

egg_spawn()

while running:

    draw_scene()
    enter()
    eggs()
    
    
    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            #Jumping
            if event.key == pygame.K_w and not is_jumping:
                        jump_velocity = -18
                        is_jumping = True

            #Numbers
            if event.key == pygame.K_1 and using_stove and num_of_eggs > 0 and not egg1:
                egg1 = True
                num_of_eggs -= 1
                num_of_sun_eggs += 1
                            
            if event.key == pygame.K_2 and using_stove and num_of_eggs > 0 and not egg2:
                egg2 = True
                num_of_eggs -= 1
                num_of_sun_eggs += 1
                            
            if event.key == pygame.K_3 and using_stove and num_of_eggs > 0 and not egg3:
                egg3 = True
                num_of_eggs -= 1
                num_of_sun_eggs += 1
                        
            if event.key == pygame.K_4 and using_stove and num_of_eggs > 0 and not egg4:
                egg4 = True
                num_of_eggs -= 1
                num_of_sun_eggs += 1


            if sold1:
                casa_door1 = True     
            if sold2:
                casa_door2 = True
            if sold3:
                casa_door3 = True
       
            #In Store
            if in_store:
                if event.key == pygame.K_1:
                    if num_of_sun_eggs >= 50:
                        num_of_sun_eggs -= 50
                        sold1 = True
                if event.key == pygame.K_2:
                    if num_of_sun_eggs >= 100:
                        num_of_sun_eggs -= 100
                        sold2 = True
                if event.key == pygame.K_3:
                    if num_of_sun_eggs >= 200:
                        num_of_sun_eggs -= 200
                        sold3 = True

            #Enter/Exit
            if event.key == pygame.K_e:

                if outside and is_aligned():

                    # Door 3 purchased
                    if casa_door3:
                        door_transition((168,166,36),yellow, "casa")
                    # Door 2 purchased
                    elif casa_door2:
                        door_transition((184,183,173),red, "casa")
                    # Door 1 purchased (door color, arrowcolor, destinations)
                    elif casa_door1:
                        door_transition(brown, yellow, "casa")
                    # No door purchased
                    else:
                        iris_close()
                        outside = False
                        in_casa = True
                        iris_open()

                elif outside and is_at_store():
                    door_transition(brown, yellow, "store")

                elif in_store:
                    door_transition(brown, yellow, "outside")

                elif in_casa:

                    # Door 3 purchased
                    if casa_door3:
                        door_transition((168,166,36),yellow, "outside")
                    # Door 2 purchased
                    elif casa_door2:
                        door_transition((184,183,173),red, "outside")
                    # Door 1 purchased (door color, arrowcolor, destinations)
                    elif casa_door1:
                        door_transition(brown, yellow, "outside")
                    # No door purchased
                    else:
                        iris_close()
                        outside = True
                        in_casa = False
                        iris_open()                    

                elif using_stove:
                    using_stove = False
                    in_casa = True
                    egg1, egg2, egg3, egg4 = False, False, False, False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if oven_rect.collidepoint(event.pos):
                using_stove = True
                in_casa = False
        
    # Check held keys
    keys = pygame.key.get_pressed()

    if egg1:  draw_sun_egg(180,60)
    if egg2:  draw_sun_egg(640,60)
    if egg3:  draw_sun_egg(180,480)
    if egg4:  draw_sun_egg(640,480)

    #outside
    if outside == True:
        if keys[pygame.K_a]:
            casa_x += 5
            door_store_x += 5
            bad_egg_x += 5
            
                

        if keys[pygame.K_d]:
            casa_x -= 5
            door_store_x -= 5
            bad_egg_x -= 5
            

    if is_jumping:
        philips_y += jump_velocity
        jump_velocity += gravity

    if philips_y >= philips_ground_y:
        philips_y = philips_ground_y
        jump_velocity = 0
        is_jumping = False

    
    
    egg_collision()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()