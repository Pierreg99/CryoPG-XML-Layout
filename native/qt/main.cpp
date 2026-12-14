#include <QApplication>
#include <QWidget>
#include "ui_main.h"
int main(int argc, char **argv) {
    QApplication app(argc, argv);
    QWidget window;
    Ui::MainWindow ui;
    ui.setupUi(&window);
    QObject::connect(ui.launch, &QPushButton::clicked, &window, [&]{ ui.status->setText("Ready"); });
    window.show();
    if (app.arguments().contains("--smoke")) { ui.launch->click(); return ui.status->text() == "Ready" ? 0 : 1; }
    return app.exec();
}
