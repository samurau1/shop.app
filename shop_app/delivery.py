import pygame
import sys
pygame.init()

WITDH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WITDH, HEIGHT))
pygame.display.set_caption("Delivery simulator game")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
GREEN = (100, 200, 100)
BLUE = (100, 100, 255)
RED = (200, 50, 50)
BLACK = (0, 0, 0)


player_size = 40
player_x = 100
player_y = 100
player_speed = 5

package_size = 30
package_x = 300
package_y = 200
has_package = False

house_size = 80
house_x = 600
house_y = 400

font = pygame.font.SysFont (None, 36)


game_over = False
win = False

while True:
    screen.fill(GREEN)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    keys = pygame.key.get_pressed()
    
    if not game_over and not win:
        #movement
        
        if keys[pygame.K_w]:
            player_y -= player_speed
        if keys[pygame.K_s]:
            player_y += player_speed
        if keys[pygame.K_a]:
            player_x -= player_speed
        if keys[pygame.K_d]:
            player_x += player_speed
            
    
    #border
    
        player_x = max(0, min(WITDH - player_size, player_x))  
        player_y = max(0, min(HEIGHT - player_size, player_y)) 
        
    #rectangles
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    package_rect = pygame.Rect(package_x, package_y, package_size, package_size)
    house_rect = pygame.Rect(house_x, house_y, house_size, house_size)
    
    
    #pick up package
    if player_rect.colliderect(package_rect) and not has_package:
        has_package = True
    
    #package follow player
    if has_package:
        package_x = player_x + 5
        package_y = player_y - 35
    
    #delivery
    if player_rect.colliderect(house_rect) and has_package:
        win = True
    
    
    #=======Draw ================
    
    #house
    pygame.draw.rect(screen, BLUE, house_rect)
    
    #package
    if not has_package:
        pygame.draw.rect(screen, RED, package_rect)
    else:
        pygame.draw.rect(screen, RED, (package_x, package_y, package_size, package_size))
        
#player

    pygame.draw.rect(screen, BLACK, player_rect)
    
    #=================== TEXT ==================
    
    if not has_package:
        text = font.render("FIND THE PACKAGE", True, BLACK)
        screen.blit(text, (20, 20))
    else:
        text = font.render("DELIVERY TO THE BLACK", True, BLACK)
        screen.blit(text, (20, 20))
        
    if win:
        win_text = font.render("YOU WON!", True, BLACK)
        screen.blit(win_text, (WITDH // 2 - 80, HEIGHT // 2))
    
    pygame.display.flip()
    clock.tick(60)