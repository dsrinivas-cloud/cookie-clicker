from nicegui import ui
playercount = 0
chocolate_chip_cookie = False
def get_score(cookietype):
        global playercount,chocolate,cookie_counter
        if cookietype =="cookie":
                playercount = playercount+1
        elif cookietype =="chocolate chip cookie":
                playercount = playercount+2 
        ui.notify(f'You have {playercount} !')
        make_button()
def make_button():
        global playercount,cookie,chocolate,chocolate_chip_cookie   
        if playercount == 0:
                cookie = ui.button( ' Cookie!', on_click=lambda: get_score("cookie"))
        if playercount >= 10 and chocolate_chip_cookie == False:
                chocolate = ui.button( ' Chocolate chip cookie!', on_click=lambda: get_score("chocolate chip cookie"))
                chocolate_chip_cookie = True
make_button()
ui.run(on_air= 'iUKpB6L09Ma72fF8')



