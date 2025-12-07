import pygame
import numpy as np
from taxi_env import TaxiEnv

GRAY = (75,75,75)
BLUE = (50,120,255)
GREEN = (0,200,0)
YELLOW = (255,230,50)
BLACK = (0,0,0)
WHITE = (255,255,255)

CELL = 80
LEGEND = 70

def draw_star(screen, x, y, color):
    points = [
        (x, y-15), (x+5, y-5), (x+15, y-5),
        (x+8, y+2), (x+10, y+12),
        (x, y+6), (x-10, y+12),
        (x-8, y+2), (x-15, y-5), (x-5, y-5)
    ]
    pygame.draw.polygon(screen, color, points)

def draw_legend(screen, font):
    legend_rect = pygame.Rect(0,0,screen.get_width(),LEGEND)
    pygame.draw.rect(screen,(30,30,30),legend_rect)

    items = [
        ("Taksi", YELLOW),
        ("Yolcu", BLUE),
        ("Hedef", GREEN)
    ]
    x = 10
    for text, col in items:
        pygame.draw.rect(screen, col,(x,20,20,20))
        label = font.render(text, True, WHITE)
        screen.blit(label,(x+30,20))
        x += 130

def play():
    Q = np.load("q_taxi6.npy")
    env = TaxiEnv()

    pygame.init()
    font = pygame.font.SysFont("Arial",22)
    screen = pygame.display.set_mode((env.size*CELL, env.size*CELL + LEGEND))
    pygame.display.set_caption("Taxi RL 6x6 - Shape Version")

    for ep in range(5):
        s = env.reset()

        for step in range(100):
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    return

            valid = env.get_valid_actions()
            a = np.argmax(Q[s] * valid)
            s,_,done,_ = env.step(a)

            screen.fill(BLACK)
            draw_legend(screen, font)

            for y in range(env.size):
                for x in range(env.size):
                    pygame.draw.rect(screen, GRAY,
                                    (x*CELL, y*CELL+LEGEND, CELL-2, CELL-2))

                    if (x,y) in env.blocks:
                        pygame.draw.rect(screen, (200,0,0),
                                        (x*CELL, y*CELL+LEGEND, CELL-2, CELL-2))
                        continue

            tx,ty,p,dest = env.decode(s)

            if p < 5:
                px,py = env.locs[p]
                pygame.draw.circle(screen, BLUE,
                    (px*CELL+CELL//2, py*CELL+CELL//2+LEGEND), 20)

            dx,dy = env.locs[dest]
            draw_star(screen, dx*CELL+CELL//2, dy*CELL+CELL//2+LEGEND, GREEN)

            pygame.draw.rect(screen, YELLOW,
                (tx*CELL+15, ty*CELL+15+LEGEND, CELL-30, CELL-30))
            t_txt = font.render("T", True, BLACK)
            screen.blit(t_txt,
                (tx*CELL + CELL//2 - 7, ty*CELL + CELL//2 + LEGEND - 12))

            ep_txt = font.render(f"Episode {ep+1}  Step {step+1}", True, WHITE)
            screen.blit(ep_txt,(10, screen.get_height()-30))

            pygame.display.update()
            pygame.time.wait(180)

            if done: break

    pygame.quit()

if __name__ == "__main__":
    play()
