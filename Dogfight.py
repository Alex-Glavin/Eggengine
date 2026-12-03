#Marcus Downs, 24/11
#hi! I made this fighter plane combat game, pretty simple to play I guess, was NOT simple to make, anyone can make an edit, but please, use # notes 
#to describe what you did both at the top, and where you did it
#Thanks!
#Also, to whoever the admin is, I'd love this to be added to the EggEngine    #Reply, Done Marqui :)#
import tkinter as tk
import math
import random

WIDTH = 1200
HEIGHT = 700
FPS = 90
TICK_MS = max(1, 1000 // FPS)

PLAYER_MAX_HP = 100
PLAYER_MAX_BOOST = 100
PLAYER_SPEED = 3.0
PLAYER_BOOST_SPEED = 5.0
PLAYER_TURN_SPEED = 2.8
PLAYER_FIRE_COOLDOWN = 9
PLAYER_BULLET_DAMAGE = 14
PLAYER_HITBOX = 16
PLAYER_BOOST_DRAIN = 0.85
PLAYER_BOOST_REGEN = 0.25

AI_MAX_HP = 100
AI_SPEED = 2.35
AI_TURN_SPEED = 1.65
AI_FIRE_COOLDOWN = 22
AI_BULLET_DAMAGE = 6
AI_HITBOX = 36
AI_FIRE_RANGE = 380
AI_FIRE_ANGLE = 9
AI_WANDER_CHANCE = 0.45

BULLET_SPEED = 8.0
BULLET_LIFETIME = 85


class FighterPlane:
    def __init__(self, x, y, angle, color, is_player=False):
        self.x = x
        self.y = y
        self.angle = angle
        self.color = color
        self.is_player = is_player

        self.max_hp = PLAYER_MAX_HP if is_player else AI_MAX_HP
        self.hp = self.max_hp
        self.boost = PLAYER_MAX_BOOST
        self.cooldown = 0
        self.score = 0
        self.trail = []

        self.ai_state = "chase"
        self.ai_state_timer = 0
        self.ai_turn_dir = 1

    def reset(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle
        self.hp = self.max_hp
        self.boost = PLAYER_MAX_BOOST
        self.cooldown = 0
        self.trail.clear()
        self.ai_state = "wander"
        self.ai_state_timer = 90
        self.ai_turn_dir = random.choice([-1, 1])

    def move(self, turn_dir, boosting):
        turn_rate = PLAYER_TURN_SPEED if self.is_player else AI_TURN_SPEED
        self.angle = (self.angle + turn_dir * turn_rate) % 360

        base_speed = PLAYER_SPEED if self.is_player else AI_SPEED
        if boosting and self.boost > 1:
            speed = PLAYER_BOOST_SPEED if self.is_player else AI_SPEED * 1.35
            self.boost = max(0, self.boost - PLAYER_BOOST_DRAIN)
        else:
            speed = base_speed
            self.boost = min(PLAYER_MAX_BOOST, self.boost + PLAYER_BOOST_REGEN)

        rad = math.radians(self.angle)
        self.x += math.cos(rad) * speed
        self.y += math.sin(rad) * speed

        if self.x < 0:
            self.x += WIDTH
        elif self.x > WIDTH:
            self.x -= WIDTH
        if self.y < 0:
            self.y += HEIGHT
        elif self.y > HEIGHT:
            self.y -= HEIGHT

        self.trail.append((self.x, self.y, 12 if boosting else 7))
        if len(self.trail) > 24:
            self.trail.pop(0)

        if self.cooldown > 0:
            self.cooldown -= 1

    def can_shoot(self):
        return self.cooldown == 0

    def shoot(self):
        self.cooldown = PLAYER_FIRE_COOLDOWN if self.is_player else AI_FIRE_COOLDOWN
        rad = math.radians(self.angle)
        nose_x = self.x + math.cos(rad) * 22
        nose_y = self.y + math.sin(rad) * 22
        return Bullet(nose_x, nose_y, self.angle, self.color, self.is_player)

    def get_polygon(self):
        rad = math.radians(self.angle)
        cos_a = math.cos(rad)
        sin_a = math.sin(rad)

        local_pts = [
            (22, 0),
            (-14, -14),
            (-8, 0),
            (-14, 14),
        ]
        world_pts = []
        for lx, ly in local_pts:
            wx = self.x + (lx * cos_a - ly * sin_a)
            wy = self.y + (lx * sin_a + ly * cos_a)
            world_pts.extend([wx, wy])
        return world_pts


class Bullet:
    def __init__(self, x, y, angle, color, from_player):
        self.x = x
        self.y = y
        self.angle = angle
        self.color = color
        self.from_player = from_player
        self.life = BULLET_LIFETIME

    def update(self):
        rad = math.radians(self.angle)
        self.x += math.cos(rad) * BULLET_SPEED
        self.y += math.sin(rad) * BULLET_SPEED

        self.x %= WIDTH
        self.y %= HEIGHT
        self.life -= 1


class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1.0, 4.0)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.life = random.randint(20, 40)
        self.color = color

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.95
        self.vy *= 0.95
        self.life -= 1


class DogfightGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sky Duel - PvC Fighter Ace")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#0d1b2a", highlightthickness=0)
        self.canvas.pack()

        self.clouds = [
            (random.randint(0, WIDTH), random.randint(0, HEIGHT), random.randint(55, 120))
            for _ in range(12)
        ]

        self.player = FighterPlane(160, HEIGHT // 2, 0, "#38bdf8", is_player=True)
        self.enemy = FighterPlane(WIDTH - 120, HEIGHT // 2 - 120, 315, "#f43f5e", is_player=False)
        self.enemy.ai_state = "wander"
        self.enemy.ai_state_timer = 110

        self.bullets = []
        self.particles = []
        self.keys = set()
        self.game_over = False
        self.winner_text = ""

        self.root.bind("<KeyPress>", self.on_key_down)
        self.root.bind("<KeyRelease>", self.on_key_up)

        self.loop()

    def on_key_down(self, event):
        key = event.keysym.lower()
        self.keys.add(key)
        if key == "r" and self.game_over:
            self.restart_round()

    def on_key_up(self, event):
        key = event.keysym.lower()
        self.keys.discard(key)

    def restart_round(self):
        self.player.reset(160, HEIGHT // 2, 0)
        self.enemy.reset(WIDTH - 120, HEIGHT // 2 - 120, 315)
        self.bullets.clear()
        self.particles.clear()
        self.game_over = False

    def spawn_explosion(self, x, y, color, count=20):
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def update_ai(self):
        dx = self.player.x - self.enemy.x
        dy = self.player.y - self.enemy.y
        if dx > WIDTH / 2:
            dx -= WIDTH
        elif dx < -WIDTH / 2:
            dx += WIDTH
        if dy > HEIGHT / 2:
            dy -= HEIGHT
        elif dy < -HEIGHT / 2:
            dy += HEIGHT

        dist = math.hypot(dx, dy)
        target_angle = math.degrees(math.atan2(dy, dx)) % 360
        angle_diff = (target_angle - self.enemy.angle + 540) % 360 - 180

        self.enemy.ai_state_timer -= 1

        if self.enemy.ai_state_timer <= 0:
            if random.random() < AI_WANDER_CHANCE:
                self.enemy.ai_state = "wander"
                self.enemy.ai_state_timer = random.randint(135, 270)
                self.enemy.ai_turn_dir = random.choice([-1, 0, 1])
            else:
                self.enemy.ai_state = "chase"
                self.enemy.ai_state_timer = random.randint(150, 260)

        if self.enemy.ai_state == "wander":
            if random.random() < 0.015:
                self.enemy.ai_turn_dir = random.choice([-1, 0, 1])
            turn_dir = self.enemy.ai_turn_dir
            boosting = False
        else:
            if abs(angle_diff) < 5:
                turn_dir = 0
            else:
                turn_dir = 1 if angle_diff > 0 else -1
            boosting = False

        self.enemy.move(turn_dir, boosting)

        if (
            self.enemy.ai_state == "chase"
            and abs(angle_diff) < AI_FIRE_ANGLE
            and dist < AI_FIRE_RANGE
            and self.enemy.can_shoot()
        ):
            self.bullets.append(self.enemy.shoot())

    def update(self):
        if self.game_over:
            for p in self.particles[:]:
                p.update()
                if p.life <= 0:
                    self.particles.remove(p)
            return

        turn = 0
        if "left" in self.keys or "a" in self.keys:
            turn -= 1
        if "right" in self.keys or "d" in self.keys:
            turn += 1
        boosting = "shift_l" in self.keys or "shift_r" in self.keys or "up" in self.keys or "w" in self.keys

        self.player.move(turn, boosting)

        if "space" in self.keys and self.player.can_shoot():
            self.bullets.append(self.player.shoot())

        self.update_ai()

        for b in self.bullets[:]:
            b.update()
            if b.life <= 0:
                self.bullets.remove(b)
                continue

            if b.from_player:
                if math.hypot(b.x - self.enemy.x, b.y - self.enemy.y) < AI_HITBOX:
                    self.enemy.hp = max(0, self.enemy.hp - PLAYER_BULLET_DAMAGE)
                    self.spawn_explosion(b.x, b.y, "#fbbf24", count=8)
                    self.bullets.remove(b)
            else:
                if math.hypot(b.x - self.player.x, b.y - self.player.y) < PLAYER_HITBOX:
                    self.player.hp = max(0, self.player.hp - AI_BULLET_DAMAGE)
                    self.spawn_explosion(b.x, b.y, "#fbbf24", count=6)
                    self.bullets.remove(b)

        for p in self.particles[:]:
            p.update()
            if p.life <= 0:
                self.particles.remove(p)

        if self.enemy.hp <= 0:
            self.game_over = True
            self.player.score += 1
            self.winner_text = "VICTORY! Enemy Ace Down!"
            self.spawn_explosion(self.enemy.x, self.enemy.y, "#f43f5e", count=50)
        elif self.player.hp <= 0:
            self.game_over = True
            self.enemy.score += 1
            self.winner_text = "DEFEAT! You Were Shot Down!"
            self.spawn_explosion(self.player.x, self.player.y, "#38bdf8", count=50)

    def draw_hud(self):
        player_hp_ratio = self.player.hp / self.player.max_hp
        player_boost_ratio = self.player.boost / PLAYER_MAX_BOOST
        enemy_hp_ratio = self.enemy.hp / self.enemy.max_hp

        self.canvas.create_text(20, 20, anchor="w", text=f"YOU (Score: {self.player.score})", fill="#38bdf8", font=("Consolas", 12, "bold"))
        self.canvas.create_rectangle(20, 35, 220, 49, outline="#38bdf8", width=1)
        self.canvas.create_rectangle(20, 35, 20 + 200 * player_hp_ratio, 49, fill="#38bdf8", width=0)

        self.canvas.create_rectangle(20, 55, 170, 63, outline="#94a3b8", width=1)
        self.canvas.create_rectangle(20, 55, 20 + 150 * player_boost_ratio, 63, fill="#fbbf24", width=0)

        ai_status = "Cruising" if self.enemy.ai_state == "wander" else "Engaging"
        self.canvas.create_text(WIDTH - 20, 20, anchor="e", text=f"CPU PILOT [{ai_status}] (Score: {self.enemy.score})", fill="#f43f5e", font=("Consolas", 12, "bold"))
        self.canvas.create_rectangle(WIDTH - 220, 35, WIDTH - 20, 49, outline="#f43f5e", width=1)
        self.canvas.create_rectangle(WIDTH - 20 - 200 * enemy_hp_ratio, 35, WIDTH - 20, 49, fill="#f43f5e", width=0)

        self.canvas.create_text(
            WIDTH // 2, HEIGHT - 15,
            text=f"A/D or Left/Right: Turn   |   W / Up / Shift: Afterburner   |   Space: Fire   |   {FPS} FPS",
            fill="#64748b", font=("Consolas", 10)
        )

    def draw(self):
        self.canvas.delete("all")

        for cx, cy, r in self.clouds:
            self.canvas.create_oval(cx - r, cy - r * 0.6, cx + r, cy + r * 0.6, fill="#15263a", outline="")

        for plane in (self.player, self.enemy):
            for i, (tx, ty, size) in enumerate(plane.trail):
                r = (i / len(plane.trail)) * (size * 0.4)
                self.canvas.create_oval(tx - r, ty - r, tx + r, ty + r, fill="#334155", outline="")

        if self.player.hp > 0:
            self.canvas.create_polygon(self.player.get_polygon(), fill=self.player.color, outline="white", width=1.5)
        if self.enemy.hp > 0:
            self.canvas.create_polygon(self.enemy.get_polygon(), fill=self.enemy.color, outline="white", width=1.5)

        for b in self.bullets:
            self.canvas.create_oval(b.x - 3, b.y - 3, b.x + 3, b.y + 3, fill="#fde047", outline=b.color)

        for p in self.particles:
            r = max(1, p.life // 6)
            self.canvas.create_oval(p.x - r, p.y - r, p.x + r, p.y + r, fill=p.color, outline="")

        self.draw_hud()

        if self.game_over:
            self.canvas.create_rectangle(WIDTH // 2 - 220, HEIGHT // 2 - 55, WIDTH // 2 + 220, HEIGHT // 2 + 55, fill="#0f172a", outline="#94a3b8", width=2)
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2 - 15, text=self.winner_text, fill="white", font=("Consolas", 18, "bold"))
            self.canvas.create_text(WIDTH // 2, HEIGHT // 2 + 22, text="Press 'R' to Dogfight Again", fill="#38bdf8", font=("Consolas", 12))

    def loop(self):
        self.update()
        self.draw()
        self.root.after(TICK_MS, self.loop)


def launch_dogfight(master=None):
  
    owns_root = master is None
    window = tk.Tk() if owns_root else tk.Toplevel(master)
    game = DogfightGame(window)
    if owns_root:
        window.mainloop()
    return game



#if __name__ == "__main__":
    #launch_dogfight()
#just need to start with the launch_dogfight(), thats all to run it. 
