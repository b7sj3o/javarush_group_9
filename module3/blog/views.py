from django.http import HttpResponse, JsonResponse


POSTS = [
    {"id": 1, "title": "Перший запуск Django"},
    {"id": 2, "title": "Проєкт і застосунок: у чому різниця"},
]

links = "<a href='/blog'>Головна</a> | <a href='/blog/about'>Про нас</a> | <a href='/blog/posts'>Пости</a><hr />"


def index(request):
    items = "".join(f"<li>{post["title"]}</li>" for post in POSTS)
    return HttpResponse(f"{links}<h1>Привіт! Це мій застосунок!</h1><ul>{items}</ul>")


def about(request):
    print(request)
    print(request.method)
    print(request.user)
    
    return HttpResponse(f"{links}<h1>Про блог</h1><p>Вчимо Django, модуль 3.</p>")


def posts(request):
    return JsonResponse({"posts": POSTS})