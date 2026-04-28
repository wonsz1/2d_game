import pygame
import sys

# Initialize Pygame
pygame.init()

# Game constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
SKY_BLUE = (135, 206, 235)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Player constants
PLAYER_WIDTH = 30
PLAYER_HEIGHT = 40
PLAYER_SPEED = 5
JUMP_STRENGTH = -15
GRAVITY = 0.8

# Enemy constants
ENEMY_WIDTH = 25
ENEMY_HEIGHT = 25
ENEMY_SPEED = 2
ENEMY_PATROL_DISTANCE = 100

# Chest constants
CHEST_WIDTH = 30
CHEST_HEIGHT = 25
ITEM_SIZE = 15

class Item:
    def __init__(self, x, y, item_type="coin"):
        self.rect = pygame.Rect(x, y, ITEM_SIZE, ITEM_SIZE)
        self.item_type = item_type
        self.collected = False
        
    def draw(self, screen):
        if not self.collected:
            if self.item_type == "coin":
                pygame.draw.circle(screen, YELLOW, self.rect.center, ITEM_SIZE // 2)
                pygame.draw.circle(screen, ORANGE, self.rect.center, ITEM_SIZE // 3)
            elif self.item_type == "health":
                pygame.draw.rect(screen, RED, self.rect)
                pygame.draw.rect(screen, WHITE, (self.rect.x + 5, self.rect.y + 5, 5, 5))
            elif self.item_type == "powerup":
                pygame.draw.polygon(screen, GREEN, [
                    (self.rect.centerx, self.rect.top),
                    (self.rect.right, self.rect.centery),
                    (self.rect.centerx, self.rect.bottom),
                    (self.rect.left, self.rect.centery)
                ])

class Chest:
    def __init__(self, x, y, contents=None):
        self.rect = pygame.Rect(x, y, CHEST_WIDTH, CHEST_HEIGHT)
        self.contents = contents if contents else ["coin"]
        self.opened = False
        
    def open(self):
        if not self.opened:
            self.opened = True
            return self.contents
        return []
    
    def draw(self, screen):
        if self.opened:
            # Draw opened chest
            pygame.draw.rect(screen, BROWN, self.rect)
            pygame.draw.rect(screen, DARK_BROWN, self.rect, 2)
            # Draw open lid
            pygame.draw.rect(screen, DARK_BROWN, 
                           (self.rect.x - 5, self.rect.y - 10, self.rect.width + 10, 10))
        else:
            # Draw closed chest
            pygame.draw.rect(screen, BROWN, self.rect)
            pygame.draw.rect(screen, DARK_BROWN, self.rect, 2)
            # Draw lock
            lock_x = self.rect.centerx - 3
            lock_y = self.rect.centery - 3
            pygame.draw.circle(screen, YELLOW, (lock_x, lock_y), 3)
            pygame.draw.circle(screen, BLACK, (lock_x, lock_y), 1)

class Enemy:
    def __init__(self, x, y, enemy_type="patrol"):
        self.rect = pygame.Rect(x, y, ENEMY_WIDTH, ENEMY_HEIGHT)
        self.enemy_type = enemy_type
        self.vel_x = 0
        self.vel_y = 0
        self.start_x = x
        self.start_y = y
        self.direction = 1  # 1 for right, -1 for left
        self.on_ground = False
        self.health = 3
        self.damage = 1
        
    def update(self, platforms, player):
        # Apply gravity
        self.vel_y += GRAVITY
        
        # Different AI behaviors based on type
        if self.enemy_type == "patrol":
            self.patrol_behavior()
        elif self.enemy_type == "chase":
            self.chase_behavior(player)
        elif self.enemy_type == "stationary":
            self.stationary_behavior()
        
        # Update position
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        # Check collisions with platforms
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                # Landing on top
                if self.vel_y > 0 and self.rect.bottom > platform.top:
                    self.rect.bottom = platform.top
                    self.vel_y = 0
                    self.on_ground = True
                # Hitting from below
                elif self.vel_y < 0 and self.rect.top < platform.bottom:
                    self.rect.top = platform.bottom
                    self.vel_y = 0
                # Side collisions
                elif self.vel_x > 0 and self.rect.right > platform.left:
                    self.rect.right = platform.left
                    self.direction = -1  # Reverse direction
                elif self.vel_x < 0 and self.rect.left < platform.right:
                    self.rect.left = platform.right
                    self.direction = 1   # Reverse direction
        
        # Keep enemy on screen
        if self.rect.left < 0:
            self.rect.left = 0
            self.direction = 1
        elif self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.direction = -1
            
        # Reset velocity
        self.vel_x = 0
    
    def patrol_behavior(self):
        """Simple back and forth patrol"""
        distance = abs(self.rect.x - self.start_x)
        
        if distance >= ENEMY_PATROL_DISTANCE:
            self.direction *= -1
            
        self.vel_x = ENEMY_SPEED * self.direction
    
    def chase_behavior(self, player):
        """Chase the player when nearby"""
        distance_to_player = abs(self.rect.x - player.rect.x)
        
        if distance_to_player < 200:  # Chase range
            if player.rect.x < self.rect.x:
                self.vel_x = -ENEMY_SPEED * 1.5  # Faster when chasing
                self.direction = -1
            else:
                self.vel_x = ENEMY_SPEED * 1.5
                self.direction = 1
        else:
            self.patrol_behavior()  # Resume patrol when player is far
    
    def stationary_behavior(self):
        """Stay in place, maybe shoot or attack"""
        self.vel_x = 0
        # Could add shooting behavior here
    
    def take_damage(self, damage):
        """Enemy takes damage"""
        self.health -= damage
        return self.health <= 0
    
    def draw(self, screen):
        """Draw the enemy"""
        if self.enemy_type == "patrol":
            color = ORANGE  # Orange for patrol enemies
        elif self.enemy_type == "chase":
            color = RED  # Red for chase enemies
        else:
            color = YELLOW  # Yellow for stationary
            
        pygame.draw.rect(screen, color, self.rect)
        
        # Draw eyes to show direction
        eye_y = self.rect.y + 6
        if self.direction > 0:  # Facing right
            pygame.draw.circle(screen, BLACK, (self.rect.right - 5, eye_y), 2)
            pygame.draw.circle(screen, BLACK, (self.rect.right - 5, eye_y + 6), 2)
        else:  # Facing left
            pygame.draw.circle(screen, BLACK, (self.rect.left + 5, eye_y), 2)
            pygame.draw.circle(screen, BLACK, (self.rect.left + 5, eye_y + 6), 2)
        
        # Draw health bar
        if self.health < 3:
            bar_width = 20
            bar_height = 3
            bar_x = self.rect.x + (ENEMY_WIDTH - bar_width) // 2
            bar_y = self.rect.y - 8
            
            pygame.draw.rect(screen, RED, (bar_x, bar_y, bar_width, bar_height))
            health_width = int(bar_width * (self.health / 3))
            pygame.draw.rect(screen, GREEN, (bar_x, bar_y, health_width, bar_height))

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.facing_right = True
        
        # Health and stats
        self.max_health = 10
        self.health = self.max_health
        self.defense = 0
        
        # Inventory
        self.inventory = {
            "coins": 0,
            "health_potions": 0,
            "powerups": 0
        }
        
    def update(self, platforms):
        # Apply gravity
        self.vel_y += GRAVITY
        
        # Update position
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        # Check collisions
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                # Landing on top
                if self.vel_y > 0 and self.rect.bottom > platform.top:
                    self.rect.bottom = platform.top
                    self.vel_y = 0
                    self.on_ground = True
                # Hitting from below
                elif self.vel_y < 0 and self.rect.top < platform.bottom:
                    self.rect.top = platform.bottom
                    self.vel_y = 0
                # Side collisions
                elif self.vel_x > 0 and self.rect.right > platform.left:
                    self.rect.right = platform.left
                elif self.vel_x < 0 and self.rect.left < platform.right:
                    self.rect.left = platform.right
        
        # Keep player on screen
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            
        # Reset horizontal velocity
        self.vel_x = 0
    
    def move_left(self):
        self.vel_x = -PLAYER_SPEED
        self.facing_right = False
        
    def move_right(self):
        self.vel_x = PLAYER_SPEED
        self.facing_right = True
        
    def jump(self):
        if self.on_ground:
            self.vel_y = JUMP_STRENGTH
    
    def take_damage(self, damage):
        """Player takes damage"""
        actual_damage = max(1, damage - self.defense)
        self.health -= actual_damage
        return self.health <= 0
    
    def heal(self, amount):
        """Heal the player"""
        self.health = min(self.max_health, self.health + amount)
    
    def add_to_inventory(self, item_type, count=1):
        """Add item to inventory"""
        if item_type == "coin":
            self.inventory["coins"] += count
        elif item_type == "health":
            self.inventory["health_potions"] += count
        elif item_type == "powerup":
            self.inventory["powerups"] += count
    
    def use_health_potion(self):
        """Use a health potion if available"""
        if self.inventory["health_potions"] > 0:
            self.inventory["health_potions"] -= 1
            self.heal(3)
            return True
        return False
    
    def draw(self, screen):
        # Draw simple rectangle player
        pygame.draw.rect(screen, RED, self.rect)
        # Draw eyes to show direction
        eye_y = self.rect.y + 8
        if self.facing_right:
            pygame.draw.circle(screen, WHITE, (self.rect.right - 8, eye_y), 3)
            pygame.draw.circle(screen, WHITE, (self.rect.right - 8, eye_y + 8), 3)
        else:
            pygame.draw.circle(screen, WHITE, (self.rect.left + 8, eye_y), 3)
            pygame.draw.circle(screen, WHITE, (self.rect.left + 8, eye_y + 8), 3)

class Game:
    def __init__(self):
        """Initialize the game window and settings"""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("2D Platformer Game")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Initialize player
        self.player = Player(100, 300)
        
        # Create enemies
        self.enemies = [
            Enemy(300, 400, "patrol"),  # Patrol enemy on platform
            Enemy(500, 280, "chase"),   # Chase enemy higher up
            Enemy(650, 180, "patrol"),  # Another patrol enemy
            Enemy(150, 480, "stationary"),  # Stationary enemy
        ]
        
        # Create forest biome platforms
        self.platforms = [
            # Ground level
            pygame.Rect(0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50),  # Ground
            
            # Lower level platforms
            pygame.Rect(100, 480, 80, 15),   # Small platform
            pygame.Rect(250, 450, 120, 15),  # Medium platform
            pygame.Rect(450, 470, 100, 15),  # Another platform
            pygame.Rect(650, 440, 90, 15),   # Right platform
            
            # Mid level platforms
            pygame.Rect(150, 350, 100, 15),  # Tree platform
            pygame.Rect(350, 320, 80, 15),   # Higher platform
            pygame.Rect(500, 340, 120, 15),  # Wide platform
            pygame.Rect(680, 300, 70, 15),   # Right high platform
            
            # Upper level platforms
            pygame.Rect(200, 220, 80, 15),   # Upper platform
            pygame.Rect(400, 180, 100, 15),  # High platform
            pygame.Rect(600, 200, 90, 15),   # Upper right
            
            # Tree trunk platforms (vertical)
            pygame.Rect(50, 200, 20, 280),   # Left tree trunk
            pygame.Rect(730, 150, 20, 350),  # Right tree trunk
        ]
        
        # Create chests and items
        self.chests = [
            Chest(200, 425, ["coin", "coin", "health"]),  # Chest on lower platform
            Chest(400, 295, ["powerup", "coin"]),        # Chest on mid platform
            Chest(550, 155, ["coin", "coin", "coin", "powerup"]),  # Chest on upper platform
        ]
        
        self.items = []  # Will hold items when chests are opened
        
        # Forest decorations (non-colliding)
        self.decorations = [
            # Trees
            {'type': 'tree', 'x': 60, 'y': 150, 'width': 40, 'height': 60},
            {'type': 'tree', 'x': 740, 'y': 100, 'width': 40, 'height': 60},
            {'type': 'tree', 'x': 300, 'y': 400, 'width': 35, 'height': 50},
            {'type': 'tree', 'x': 550, 'y': 380, 'width': 35, 'height': 50},
            
            # Bushes
            {'type': 'bush', 'x': 180, 'y': 530, 'width': 30, 'height': 20},
            {'type': 'bush', 'x': 380, 'y': 530, 'width': 25, 'height': 18},
            {'type': 'bush', 'x': 580, 'y': 530, 'width': 30, 'height': 20},
            
            # Flowers
            {'type': 'flower', 'x': 220, 'y': 540, 'color': YELLOW},
            {'type': 'flower', 'x': 320, 'y': 540, 'color': ORANGE},
            {'type': 'flower', 'x': 420, 'y': 540, 'color': RED},
            {'type': 'flower', 'x': 520, 'y': 540, 'color': YELLOW},
            {'type': 'flower', 'x': 620, 'y': 540, 'color': ORANGE},
        ]
        
    def handle_events(self):
        """Handle game events like quitting"""
        keys = pygame.key.get_pressed()
        
        # Handle continuous key presses
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player.move_left()
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player.move_right()
        
        # Handle individual events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE or event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.player.jump()
                elif event.key == pygame.K_h:
                    self.player.use_health_potion()
    
    def update(self):
        """Update game logic"""
        self.player.update(self.platforms)
        
        # Update enemies
        for enemy in self.enemies[:]:  # Use slice to avoid modification during iteration
            enemy.update(self.platforms, self.player)
            
            # Check collision with player
            if self.player.rect.colliderect(enemy.rect):
                # Player takes damage
                if self.player.take_damage(enemy.damage):
                    print("Game Over! Player defeated.")
                    self.running = False
                # Knockback the player
                if self.player.rect.centerx < enemy.rect.centerx:
                    self.player.rect.x -= 30
                else:
                    self.player.rect.x += 30
        
        # Check chest interactions
        for chest in self.chests:
            if not chest.opened and self.player.rect.colliderect(chest.rect):
                # Open chest and create items
                contents = chest.open()
                for i, item_type in enumerate(contents):
                    item_x = chest.rect.x + (i % 3) * 20
                    item_y = chest.rect.y - 20 - (i // 3) * 20
                    self.items.append(Item(item_x, item_y, item_type))
        
        # Check item collection
        for item in self.items[:]:
            if not item.collected and self.player.rect.colliderect(item.rect):
                item.collected = True
                # Add item to player inventory
                self.player.add_to_inventory(item.item_type)
                print(f"Collected {item.item_type}!")
    
    def draw_decorations(self):
        """Draw forest decorations"""
        for deco in self.decorations:
            if deco['type'] == 'tree':
                # Draw tree trunk
                trunk_rect = pygame.Rect(deco['x'], deco['y'], deco['width'], deco['height'])
                pygame.draw.rect(self.screen, DARK_BROWN, trunk_rect)
                # Draw tree crown
                crown_center_x = deco['x'] + deco['width'] // 2
                crown_center_y = deco['y'] - 10
                pygame.draw.circle(self.screen, DARK_GREEN, (crown_center_x, crown_center_y), 25)
                pygame.draw.circle(self.screen, GREEN, (crown_center_x - 10, crown_center_y + 5), 20)
                pygame.draw.circle(self.screen, GREEN, (crown_center_x + 10, crown_center_y + 5), 20)
                
            elif deco['type'] == 'bush':
                bush_rect = pygame.Rect(deco['x'], deco['y'], deco['width'], deco['height'])
                pygame.draw.rect(self.screen, DARK_GREEN, bush_rect)
                pygame.draw.ellipse(self.screen, GREEN, bush_rect)
                
            elif deco['type'] == 'flower':
                # Draw stem
                stem_x = deco['x']
                stem_y = deco['y']
                pygame.draw.line(self.screen, GREEN, (stem_x, stem_y + 10), (stem_x, stem_y), 2)
                # Draw flower petals
                color = deco.get('color', YELLOW)
                pygame.draw.circle(self.screen, color, (stem_x, stem_y), 5)
                pygame.draw.circle(self.screen, WHITE, (stem_x, stem_y), 2)
    
    def draw_ui(self):
        """Draw the user interface"""
        font = pygame.font.Font(None, 20)
        
        # Draw health bar
        bar_width = 200
        bar_height = 20
        bar_x = 10
        bar_y = 40
        
        # Health bar background
        pygame.draw.rect(self.screen, BLACK, (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4))
        pygame.draw.rect(self.screen, RED, (bar_x, bar_y, bar_width, bar_height))
        
        # Health bar fill
        health_width = int(bar_width * (self.player.health / self.player.max_health))
        pygame.draw.rect(self.screen, GREEN, (bar_x, bar_y, health_width, bar_height))
        
        # Health text
        health_text = font.render(f"Health: {self.player.health}/{self.player.max_health}", True, WHITE)
        self.screen.blit(health_text, (bar_x + 5, bar_y + 2))
        
        # Draw inventory
        inv_y = 70
        inv_text = font.render("Inventory:", True, WHITE)
        self.screen.blit(inv_text, (bar_x, inv_y))
        
        # Coins
        coin_text = font.render(f"Coins: {self.player.inventory['coins']}", True, YELLOW)
        self.screen.blit(coin_text, (bar_x, inv_y + 25))
        
        # Health potions
        potion_text = font.render(f"Health Potions: {self.player.inventory['health_potions']}", True, RED)
        self.screen.blit(potion_text, (bar_x, inv_y + 50))
        
        # Powerups
        powerup_text = font.render(f"Powerups: {self.player.inventory['powerups']}", True, GREEN)
        self.screen.blit(powerup_text, (bar_x, inv_y + 75))
        
        # Instructions for using health potion
        if self.player.inventory['health_potions'] > 0:
            use_text = font.render("Press H to use health potion", True, WHITE)
            self.screen.blit(use_text, (bar_x, inv_y + 100))
    
    def draw(self):
        """Draw everything on screen"""
        # Draw sky background
        self.screen.fill(SKY_BLUE)
        
        # Draw decorations first (background)
        self.draw_decorations()
        
        # Draw platforms
        for platform in self.platforms:
            pygame.draw.rect(self.screen, BROWN, platform)
            # Add some texture to platforms
            pygame.draw.rect(self.screen, DARK_BROWN, platform, 2)
        
        # Draw player
        self.player.draw(self.screen)
        
        # Draw enemies
        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        # Draw chests
        for chest in self.chests:
            chest.draw(self.screen)
        
        # Draw items
        for item in self.items:
            item.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        # Draw instructions
        font = pygame.font.Font(None, 24)
        text = font.render("Arrow Keys/WASD: Move, Space/Up/W: Jump, ESC: Quit", True, BLACK)
        self.screen.blit(text, (10, 10))
        
        # Draw biome name
        biome_text = font.render("Forest Biome - Level 1", True, DARK_GREEN)
        self.screen.blit(biome_text, (SCREEN_WIDTH - 200, 10))
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

# Run the game
if __name__ == "__main__":
    game = Game()
    game.run()
