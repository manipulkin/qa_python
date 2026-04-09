import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    #тест1 - параметризированный тест для add_new_book (невалидные имена)
    @pytest.mark.parametrize("invalid_name", ["", "A" * 41])
    def test_add_new_book_invalid_name(self, invalid_name):
        collector = BooksCollector()
        collector.add_new_book(invalid_name)
        assert invalid_name not in collector.get_books_genre()

    #тест2 - тест для метода set_book_genre: установка жанра существующей книге
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Война и мир")
        collector.set_book_genre("Война и мир", "Комедии")
        assert collector.get_book_genre("Война и мир") == "Комедии"
    
    #тест3 - тест для метода get_book_genre: получение жанра книги по названию
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Преступление и наказание")
        collector.set_book_genre("Преступление и наказание", "Детективы")
        genre = collector.get_book_genre("Преступление и наказание")
        assert genre == "Детективы"

    #тест4 - тест для метода get_books_with_specific_genre: поиск книг по жанру
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Зеленая миля")
        collector.set_book_genre("Зеленая миля", "Ужасы")
        books = collector.get_books_with_specific_genre("Ужасы")
        assert "Зеленая миля" in books

    #тест5 - тест для метода get_books_genre: получение полного словаря 
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Книга1")
        collector.add_new_book("Книга2")
        expected = {"Книга1": "", "Книга2": ""}
        assert collector.get_books_genre() == expected

    #тест6 - тест для метода get_books_for_children: подходящие книги включаются, с возрастным рейтингом – исключаются
    def test_get_books_for_children_excludes_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book("Шрек")
        collector.set_book_genre("Шрек", "Мультфильмы")
        collector.add_new_book("Оно")
        collector.set_book_genre("Оно", "Ужасы")
        children_books = collector.get_books_for_children()
        assert "Шрек" in children_books and "Оно" not in children_books

    #тест7 - тест для метода add_book_in_favorites: добавление книги в избранное
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Приключения Шерлока Холмса")
        collector.add_book_in_favorites("Приключения Шерлока Холмса")
        assert "Приключения Шерлока Холмса" in collector.get_list_of_favorites_books()

    #тест8 - тест для метода delete_book_from_favorites: удаление книги из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Маленький принц")
        collector.add_book_in_favorites("Маленький принц")
        collector.delete_book_from_favorites("Маленький принц")
        assert "Маленький принц" not in collector.get_list_of_favorites_books()

    #тест9 - тест для метода get_list_of_favorites_books: получение списка избранных книг после добавления
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.add_book_in_favorites("Книга")
        assert collector.get_list_of_favorites_books() == ["Книга"]

    #ДОБАВЛЕНО тест10 - позитивные проверки границ имени книги (длина 1 и 40)
    @pytest.mark.parametrize("valid_name", ["A", "B" * 40])
    def test_add_new_book_valid_boundary_names(self, valid_name):
        collector = BooksCollector()
        collector.add_new_book(valid_name)
        assert valid_name in collector.get_books_genre()

    #ДОБАВЛЕНО тест11 - повторное добавление книги в коллекцию
    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book("Дубль")
        collector.add_new_book("Дубль")
        assert len(collector.get_books_genre()) == 1
        assert "Дубль" in collector.get_books_genre()

    #ДОБАВЛЕНО тест12: добавление в избранное книги, которой нет в коллекции
    def test_add_book_in_favorites_book_not_in_collection(self):
        collector = BooksCollector()
        collector.add_book_in_favorites("Несуществующая книга")
        assert collector.get_list_of_favorites_books() == []