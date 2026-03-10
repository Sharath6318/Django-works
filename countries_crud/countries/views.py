from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from json import loads

from countries.models import Countries

@method_decorator(csrf_exempt, name="dispatch")
class CountryListCreateView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        Countries.objects.create(**data)

        return JsonResponse({"data" : data})
    


