def test_home_page(client):
    # The home page needs a login, so an anonymous visitor is redirected (302)
    # to the login page. follow_redirects=True follows that redirect.
    response = client.get('/', follow_redirects=True)

    # After the redirect we land on the login page, which returns 200
    assert response.status_code == 200