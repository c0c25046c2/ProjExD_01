import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")
    bg_img2 = pg.transform.flip(bg_img,True,False)
    kouka3_img = pg.image.load("fig/3.png") ##練習３作成
    kouka3_img = pg.transform.flip(kouka3_img,True,False) ##練習３反転
    kouka_rect = kouka3_img.get_rect()
    kouka_rect.center = 300, 200 
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        
        key_lst = pg.key.get_pressed()
        if not any(key_lst):
            kouka_rect.move_ip(-1,0)
        if key_lst[pg.K_UP]:
            kouka_rect.move_ip(-1,-1)
        if key_lst[pg.K_DOWN]:
            kouka_rect.move_ip(-1,+1)
        if key_lst[pg.K_LEFT]:
            kouka_rect.move_ip(-1,0)
        if key_lst[pg.K_RIGHT]:
            kouka_rect.move_ip(+1,0)
        x = tmr % 3200
        screen.blit(bg_img, [-x, 0]) ##練習５　背景画像の移動
        screen.blit(bg_img2, [-x + 1600, 0])
        screen.blit(bg_img, [-x + 3200, 0])
        screen.blit(kouka3_img, kouka_rect) ##練習４描画
        key_lst = pg.key.get_pressed()
        pg.display.update()
        tmr += 1        
        clock.tick(200) ##練習６


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()