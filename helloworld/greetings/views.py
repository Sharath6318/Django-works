from django.shortcuts import render

from django.views.generic import View

from django.http import JsonResponse

class HellWorldView(View):

    def get(self, request, *args, **kwargs):

        data = {"message" :"Hello world"}

        return JsonResponse(data)

class GoodMorningview(View):

    def get(self, request, *args, **kwargs):

        data = {'message' : 'Good Morning'}

        return JsonResponse(data)
    
class GoodAfterNoonView(View):

    def get(self, request, *args, **kwars):

        data = {"message" : "Good Afternoon"}

        return JsonResponse(data)
    
class GoodNightView(View):
    
    def get(self, request, *args, **kwargs):

        data = {'message' : "Good Night"}

        return JsonResponse(data)
    
class AboutMeView(View):

    def get(self, request, *args, **kwargs):

        data = {
            'name' : 'sharath',
            'age' : 21,
            'from' : 'TN GDR'
        }

        return JsonResponse(data)
    
    

