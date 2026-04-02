from django.shortcuts import render, redirect, get_object_or_404
from .models import Player

# READ (list players)
def player_list(request):
    players = Player.objects.all()
    return render(request, 'players/list.html', {'players': players})


# CREATE (add player)
def add_player(request):
    if request.method == 'POST':
        Player.objects.create(
            name=request.POST['name'],
            dateJoined=request.POST['dateJoined'],
            position=request.POST['position'],
            salary=request.POST['salary'],
            contactPerson=request.POST['contactPerson']
        )
        return redirect('/')

    return render(request, 'players/add.html')


# UPDATE (edit player)
def edit_player(request, id):
    player = get_object_or_404(Player, id=id)

    if request.method == 'POST':
        player.name = request.POST['name']
        player.dateJoined = request.POST['dateJoined']
        player.position = request.POST['position']
        player.salary = request.POST['salary']
        player.contactPerson = request.POST['contactPerson']
        player.save()
        return redirect('/')

    return render(request, 'players/edit.html', {'player': player})


# DELETE (delete player)
def delete_player(request, id):
    player = get_object_or_404(Player, id=id)
    player.delete()
    return redirect('/')