from django.shortcuts import render

def pola_bintang_page(request):
    n_input = request.GET.get('n')
    result = []
    if n_input and n_input.isdigit():
        n = int(n_input)
        for i in range(n):
            row = ""
            for j in range(n):
                if i == j or i + j == n - 1:
                    row += "*"
                else:
                    row += " "
            result.append(row)
    return render(request, 'bintang.html', {'result': result, 'n': n_input})
