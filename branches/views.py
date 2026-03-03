from django.shortcuts import render, reverse

class Branch:
    def __init__(self, city, role, services, url_name, detail_text, image_path):
        self.city = city
        self.role = role
        self.services = services
        self.detail_url = reverse(url_name)
        self.detail_text = detail_text
        self.image_path = image_path # наприклад: 'img/branch-odesa.png'


def branches_list(request):
    branches = [
        Branch(
            city="Одеса, Україна",
            role="Головний офіс та логістичний хаб",
            services=[
                "Приймання та відправка вантажів по всій Україні",
                "Митне оформлення експорт",
                "Консолідація дрібних вантажів",
                "Склад тимчасового зберігання",
            ],
            url_name="odesa",
            detail_text="Детальніше про філію в Одесі",
            image_path="img/branch-odesa.png" # шлях відносно STATICFILES_DIRS або app/static/
        ),
        Branch(
            city="Орлеан, Франція",
            role="Представництво в ЄС",
            services=[
                "Митне оформлення імпорт до ЄС",
                "Доставка по всій Франції та країнах ЄС",
                "Розконсолідація та адресна доставка",
                "Супровід зворотних вантажів",
            ],
            url_name="orleans",
            detail_text="Детальніше про філію в Орлеані",
            image_path="img/branch-orleans.png"
        ),
    ]

    context = {
        'title': 'Філії',
        'branches': branches,
    }
    return render(request, 'branches_list.html', context)


def odesa(request):
    return render(request, 'odesa.html', {'title': 'Філія в Одесі'})


def orleans(request):
    return render(request, 'orleans.html', {'title': 'Філія в Орлеані'})

########################################################################################

# щоб додати зображення на картки філій, було зроблене наступне:

# 1) в класі Branch додано поле image_path для зберігання шляху до зображення (наприклад, "img/branch-odesa.png")
# 2) об'єкти передано зі вью з відповідними шляхами до зображень
# 3) додано if settings.DEBUG + static() в головний urls.py проєкту, щоб статика віддавалась у режимі розробки
# 4) прибрана кастомна мідлварь, яка не показувала конкретні помилки :))
# 5) додано {% load static %} у branch_card.html
# 6) картинка підтягується завдяки <img src="{% static branch.image_path %}" 
# 7) ну і власне додано самі зображення у відповідну папку (наприклад, company_site/static/img/branch-odesa.png)