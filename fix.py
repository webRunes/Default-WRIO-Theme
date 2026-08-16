.tabs-nav {
  position: relative;
  display: flex;
  gap: 1rem;
  z-index: 1;
  user-select: none;
}

.tabs-nav .cover,
.tabs-nav .offer {
  position: relative;
  cursor: pointer;
  transition: all 0.3s ease-in-out;
  flex: 1;
  z-index: 1;
  padding: 1rem;
  border-radius: 8px;
  white-space: nowrap;
}

.tabs-nav .cover {
  order: 1;
  background-color: #f4f4f4;
}

.tabs-nav .offer {
  order: 2;
  background-color: #f4f4f4;
}

.tabs-nav .cover.active,
.tabs-nav .offer.active {
  z-index: 3;
  background-color: #007bff;
  color: #ffffff;
  transform: translateY(-2px);
}

.tabs-nav .cover:hover,
.tabs-nav .offer:hover {
  opacity: 0.9;
  z-index: 2;
}

.tabs-nav .cover:focus,
.tabs-nav .offer:focus {
  outline: 2px solid #0056b3;
  z-index: 3;
  box-sizing: border-box;
}

@media (min-width: 768px) {
  .tabs-nav .cover {
    flex: 1.5;
  }
  .tabs-nav .offer {
    flex: 1;
  }
}

@media (max-width: 767px) {
  .tabs-nav {
    flex-direction: row;
  }
  .tabs-nav .cover,
  .tabs-nav .offer {
    flex: 1;
    font-size: 0.9rem;
  }
}