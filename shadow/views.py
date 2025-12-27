from django.shortcuts import render

# Create your views here.
def shadow_sentence(request):
    shadow_text = ""

    if request.method == "POST":
        sentence = request.POST.get("sentence")
        length = int(request.POST.get("length"))

        visible = sentence[:length]
        hidden = "*" * max(0, len(sentence) - length)

        shadow_text = visible + hidden

    return render(request, "shadow.html", {"shadow_text": shadow_text})
