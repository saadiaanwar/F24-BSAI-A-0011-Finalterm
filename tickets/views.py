from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import TicketForm
from .models import Ticket


class TicketListView(LoginRequiredMixin, ListView):
    model = Ticket
    ordering = ['-created_at']
    context_object_name = 'tickets'


class TicketDetailView(LoginRequiredMixin, DetailView):
    model = Ticket


class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        return super().form_valid(form)


class TicketUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm

    def test_func(self):
        # Only the reporter may edit; other logged-in users get 403
        return self.get_object().reporter == self.request.user
