from main import BooksCollector
import pytest


class TestBooksCollector:
    @pytest.fixture
    def collector(self):
        return BooksCollector()
    
    @pytest.fixture
    def collector_with_books(self, collector):
        collector.add_new_book('Новолуние')
        collector.add_new_book('Затмение')
        collector.add_new_book('Рассвет')
        return collector
    
    def test_add_new_book_added_once_true(self, collector):
        collector.add_new_book('Сумерки')
        collector.add_new_book('Сумерки')
        count = list(collector.books_genre.keys()).count('Сумерки')
        assert count == 1

    @pytest.mark.parametrize('genre', ['Фантастика','Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_success_true(self, collector, genre):
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', genre)
        assert collector.get_book_genre('Война и мир') == genre

    def test_get_book_genre_book_by_title_true(self, collector):
        collector.add_new_book('Ловец снов')
        collector.set_book_genre('Ловец снов', 'Ужасы')
        assert collector.get_book_genre('Ловец снов') == 'Ужасы'

    def test_get_books_with_specific_genre_invalid_genre_no_books_true(self, collector):
        collector.add_new_book('Ловец снов')
        collector.set_book_genre('Ловец снов', 'Ужасы')
        result = collector.get_books_with_specific_genre('Боевик')
        assert result == []

    def test_get_books_genre_empty_true(self, collector):
        assert collector.get_books_genre() == {}

    def test_get_books_for_children_success_true(self, collector):
        collector.add_new_book('Детская книга')
        collector.set_book_genre('Детская книга', 'Комедии')
        collector.add_new_book('Страшная книга')
        collector.set_book_genre('Страшная книга', 'Ужасы')
        children_books = collector.get_books_for_children()
        assert 'Детская книга' in children_books
        assert 'Страшная книга' not in children_books
    
    def test_add_book_in_favorites_book_not_in_dictionary_true(self, collector):
        collector.add_book_in_favorites('Not in dictionary')
        assert 'Not in dictionary' not in collector.favorites

    def test_delete_book_from_favorites_success_true(self, collector):
        collector.add_new_book('Идиот')
        collector.add_book_in_favorites('Идиот')
        assert 'Идиот' in collector.favorites
        collector.delete_book_from_favorites('Идиот')
        assert 'Идиот' not in collector.favorites

    def test_get_list_of_favorites_books_empty_true(self, collector):
        assert collector.get_list_of_favorites_books() == []

    @pytest.mark.parametrize('book1', ['Путеводитель','Саратов','Кухня'])
    def test_add_new_book_success_true(self, collector, book1):
        collector.add_new_book(book1)
        assert book1 in collector.books_genre
        assert collector.books_genre[book1] == ''
    
    def test_add_book_in_favorites_success_true(self, collector):
        collector.add_new_book('Любимая книга')
        collector.add_book_in_favorites('Любимая книга')
        assert 'Любимая книга' in collector.favorites