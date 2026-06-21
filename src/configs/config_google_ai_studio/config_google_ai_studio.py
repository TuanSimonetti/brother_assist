import time
from playwright.sync_api import Page


def config_google_ai_studio(page: Page, email, password):
    # global variables of this def
    verify_in_two_steps = ""
    google_ai_studio_api_key = ""
    google_ai_studio_api_name = ""
    google_ai_studio_api_name_project = ""
    google_ai_studio_api_project_number = ""


    page.goto("https://aistudio.google.com/")
    page.locator("//*[@id='identifierId']").fill(email)
    page.locator("/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[3]/div/div[1]/div/div/button").click()
    page.locator("/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[2]/div/div/div/span/section[2]/div/div/div[1]/div[1]/div/div/div/div/div[1]/div/div[1]/input").fill(password)
    page.locator("/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[3]/div/div[1]/div/div/button").click()
    while True:
        try:
            page.locator("/html/body/div[2]/div[1]/div[1]/div[2]/c-wiz/main/div[1]/div/h1/span").inner_text()
        except Exception as e:
            print(f"Identificador de visualizacao se a conta do google possui 2 etapas de validacao: {e}")
            break
        else:
            time.sleep(5)
            for a in range(5):
                print(a)
                time.sleep(1)
            print("Verificando, novamente, se o autenticador em duas etapas foi realizado")

    try:
        add_photo_at_perfil = page.locator("/html/body/div[1]/c-wiz[2]/div/div/div/div/div[1]/div[1]/div[1]/div").inner_text()
    except:
        if add_photo_at_perfil == "Adicione uma foto do perfil":
            try:
                page.locator("/html/body/div[1]/c-wiz[2]/div/div/div/div/div[2]/button[1]").click()
            except Exception as e:
                print(f"Erro ao tentar clicar em pular: {e}")
        else:
            try:
                google_ai_studio = page.locator("/html/body/app-root/ms-app/div/div/ms-navbar-v2/div/nav/ms-nav-items-v2/ms-nav-items-main-v2/ms-nav-items-playground-v2/a[1]/span[2]").inner_text()
            except Exception as e:
                print("Erro ao verificar se esta na pagina principal do Google AI Studio")
            else:
                if google_ai_studio == "Playground":
                    try:
                        page.locator("/html/body/app-root/ms-app/div/div/ms-navbar-v2/div/nav/div[2]/div[1]/div[4]/ms-api-key-button").click()
                    except Exception as e:
                        print(f"Erro ao clicar nas chaves de api: {e}")
                    else:
                        try:
                            page.locator("/html/body/app-root/ms-app/div/div/div[2]/div/span/ms-api-keys/div/div/ms-api-keys-header/div/div/button").click()
                        except Exception as e:
                            print(f"Erro ao clicar em 'Criar chave de API': {e}")
                        else:
                            try:
                                page.locator("//*[@id='input-F08ADD51-AB00-424A-A765-3C8A182DE77B']").fill("")
                                page.locator("//*[@id='input-F08ADD51-AB00-424A-A765-3C8A182DE77B']").fill("Assist_Bro")
                            except Exception as e:
                                print(f"Erro ao dar nome a chave de API: {e}")
                            else:
                                try:
                                    page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-api-key-creation-dialog/mat-dialog-content/ms-api-key-creation-form/mat-dialog-actions/button[2]").click()
                                except Exception as e:
                                    print(f"Erro ao tentar clicar em criar a chave de API: {e}")
                                else:
                                    time.sleep(5)
                                    try:
                                        api_key_details = page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-apikey-details-dialog/h2/div/span").inner_text()
                                    except Exception as e:
                                        print(f"Erro ao tentar verificar se a API foi criada: {e}")
                                    else:
                                        if api_key_details == "Detalhes da chave de API":
                                            google_ai_studio_api_key = page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-apikey-details-dialog/mat-dialog-content/div[1]/div[2]/div").inner_text()
                                            google_ai_studio_api_name = page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-apikey-details-dialog/mat-dialog-content/div[2]/div[2]/div").inner_text()
                                            google_ai_studio_api_name_project = page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-apikey-details-dialog/mat-dialog-content/div[3]/div[2]/div").inner_text()
                                            google_ai_studio_api_project_number = page.locator("/html/body/div[1]/div/div[2]/mat-dialog-container/div/div/ms-apikey-details-dialog/mat-dialog-content/div[4]/div[2]/div").inner_text()
                                        else:
                                            print("Error: a tela atual nao foi mapeada")


                                            #TODO: testar esse codigo, porque foi todo escrito de cabeca








