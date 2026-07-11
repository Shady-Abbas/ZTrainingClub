{
    'name': 'Z Training Club - Website',
    'version': '19.0.1.0.0',
    'summary': 'Website configuration and content for Z Training Club',
    'description': """
        Full website setup for Z Training Club (نادي التدريب الزي):
        - Company info & branding
        - Arabic (RTL) as default language
        - theme_clean applied
        - Homepage with hero, stats, services, communities & CTA sections
        - About Us, Services, Professional Communities pages
        - Navigation menu (Arabic labels)
        - 5 eLearning courses
        - 4 Workshops & Events
        - Custom footer with contact info & social links
    """,
    'author': 'Z Training Club',
    'website': 'https://ztraining.web14msserver.com',
    'category': 'Website',
    'depends': [
        'website',
        'website_slides',
        'website_event',
        'theme_clean',
    ],
    'data': [
        'data/res_company.xml',
        'data/website_config.xml',
        'data/website_views.xml',
        'data/website_pages.xml',
        'data/website_menu.xml',
        'data/slide_channels.xml',
        'data/events.xml',
    ],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
