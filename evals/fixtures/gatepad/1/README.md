# gatepad

Web page on the tablets at the three gates of a factory. A guard searches a visitor by name, checks them in, and the barrier opens. The visitors come from the reception's service, over wifi that drops several times a day. The tablet stays logged in for the whole shift and guards take turns on it.

The page is updated by copying `dist/` to the web server. The tablets are restarted once a month.

    npm run build
