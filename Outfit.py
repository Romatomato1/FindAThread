class Outfit:
    def __init__(self):
        # Placeholder images served locally from /static; replaced with the
        # user's uploaded item URLs (Azure Blob Storage) once they pick one.
        self._user_head = "/static/head.jpg"
        self._user_top = "/static/Top.jpg"
        self._user_bottom = "/static/Bottom.jpg"
        self._user_shoes = "/static/shoes.jpg"

    @property
    def user_head(self):
        return self._user_head

    @user_head.setter
    def user_head(self, new_url):
        # Optional validation or processing before setting the new URL
        self._user_head = new_url

    @property
    def user_top(self):
        return self._user_top

    @user_top.setter
    def user_top(self, new_url):
        # Optional validation or processing before setting the new URL
        self._user_top = new_url

    @property
    def user_bottom(self):
        return self._user_bottom

    @user_bottom.setter
    def user_bottom(self, new_url):
        # Optional validation or processing before setting the new URL
        self._user_bottom = new_url

    @property
    def user_shoes(self):
        return self._user_shoes

    @user_shoes.setter
    def user_shoes(self, new_url):
        # Optional validation or processing before setting the new URL
        self._user_shoes = new_url


