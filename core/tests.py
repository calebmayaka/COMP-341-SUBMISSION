from django.test import TestCase


class SiteTests(TestCase):
    def test_home_page_renders_with_static_assets(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'CHOMA BASE')
        self.assertContains(response, '/static/css/styles.css')
        self.assertContains(response, 'https://341.calebmayaka.com/')

    def test_healthz(self):
        response = self.client.get('/healthz')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok'})

    def test_robots_and_sitemap(self):
        robots = self.client.get('/robots.txt')
        self.assertEqual(robots['Content-Type'], 'text/plain')
        self.assertContains(robots, 'https://341.calebmayaka.com/sitemap.xml')
        sitemap = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap['Content-Type'], 'application/xml')
        self.assertContains(sitemap, '<loc>https://341.calebmayaka.com/</loc>')

    def test_admin_login_page(self):
        self.assertEqual(self.client.get('/admin/login/').status_code, 200)
