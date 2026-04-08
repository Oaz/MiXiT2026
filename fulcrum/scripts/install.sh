mkdir -p /opt/fulcrum
cp fulcrum /opt/fulcrum/
cp .env /opt/fulcrum/
chown -R www-data:www-data /opt/fulcrum
chmod +x /opt/fulcrum/fulcrum
cp fulcrum.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable fulcrum.service
systemctl start fulcrum.service
